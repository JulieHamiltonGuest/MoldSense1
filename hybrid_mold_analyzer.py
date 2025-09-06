import os
import base64
import json
import numpy as np
import cv2
from io import BytesIO
from PIL import Image
from openai import OpenAI
from typing import Dict, Any, Tuple

class HybridMoldAnalyzer:
    def __init__(self):
        self.openai_client = OpenAI(api_key=os.environ.get("OPENAI_API_KEY"))
        # the newest OpenAI model is "gpt-5" which was released August 7, 2025.
        # do not change this unless explicitly requested by the user
        self.model = "gpt-5"
        
    def process_image(self, image_file) -> Tuple[str, Dict[str, Any]]:
        """Process and convert image to base64"""
        try:
            image = Image.open(image_file)
            
            # Get basic image info
            image_info = {
                'width': image.width,
                'height': image.height,
                'format': getattr(image, 'format', 'Unknown'),
                'mode': image.mode
            }
            
            # Resize if needed (max 1024x1024)
            max_size = 1024
            if image.width > max_size or image.height > max_size:
                image.thumbnail((max_size, max_size), Image.Resampling.LANCZOS)
            
            # Convert to RGB
            if image.mode != 'RGB':
                image = image.convert('RGB')
            
            # Convert to base64
            buffer = BytesIO()
            image.save(buffer, format='JPEG', quality=90)
            image_base64 = base64.b64encode(buffer.getvalue()).decode('utf-8')
            
            return image_base64, image_info
            
        except Exception as e:
            raise Exception(f"Error processing image: {str(e)}")
    
    def visual_pattern_analysis(self, image_base64: str) -> Dict[str, Any]:
        """Backup visual analysis using OpenCV for pattern detection"""
        try:
            # Decode base64 image
            image_data = base64.b64decode(image_base64)
            nparr = np.frombuffer(image_data, np.uint8)
            img = cv2.imdecode(nparr, cv2.IMREAD_COLOR)
            
            if img is None:
                return {"pattern_detected": False, "reason": "Could not decode image"}
            
            # Convert to different color spaces for analysis
            hsv = cv2.cvtColor(img, cv2.COLOR_BGR2HSV)
            gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)
            
            indicators = []
            confidence_score = 0
            
            # 1. Check for dark patches (common in mold)
            dark_mask = cv2.inRange(gray, 0, 80)
            dark_percentage = (cv2.countNonZero(dark_mask) / (gray.shape[0] * gray.shape[1])) * 100
            if dark_percentage > 5:
                indicators.append(f"Dark areas detected ({dark_percentage:.1f}%)")
                confidence_score += 20
            
            # 2. Check for green/black colors (typical mold colors)
            # Green range in HSV
            green_lower = np.array([35, 40, 40])
            green_upper = np.array([85, 255, 255])
            green_mask = cv2.inRange(hsv, green_lower, green_upper)
            green_percentage = (cv2.countNonZero(green_mask) / (hsv.shape[0] * hsv.shape[1])) * 100
            
            if green_percentage > 3:
                indicators.append(f"Green coloration detected ({green_percentage:.1f}%)")
                confidence_score += 25
                
            # 3. Check for texture variations using edge detection
            edges = cv2.Canny(gray, 50, 150)
            edge_density = (cv2.countNonZero(edges) / (edges.shape[0] * edges.shape[1])) * 100
            if edge_density > 15:
                indicators.append(f"Textural variation detected ({edge_density:.1f}%)")
                confidence_score += 15
            
            # 4. Check for circular patterns (mold colonies)
            circles = cv2.HoughCircles(gray, cv2.HOUGH_GRADIENT, 1, 20,
                                     param1=50, param2=30, minRadius=10, maxRadius=100)
            if circles is not None and len(circles[0]) > 0:
                indicators.append(f"Circular patterns detected ({len(circles[0])} found)")
                confidence_score += 20
                
            # 5. Check for color variance (irregular coloring)
            color_std = np.std(img)
            if color_std > 35:
                indicators.append(f"High color variance ({color_std:.1f})")
                confidence_score += 10
            
            # Decision logic
            pattern_detected = confidence_score >= 30 or len(indicators) >= 3
            
            return {
                "pattern_detected": pattern_detected,
                "confidence": min(confidence_score, 95),
                "indicators": indicators,
                "analysis_details": {
                    "dark_percentage": dark_percentage,
                    "green_percentage": green_percentage,
                    "edge_density": edge_density,
                    "color_variance": color_std,
                    "circular_patterns": len(circles[0]) if circles is not None else 0
                }
            }
            
        except Exception as e:
            return {
                "pattern_detected": False,
                "error": f"Visual analysis error: {str(e)}",
                "confidence": 0
            }
    
    def ai_mold_analysis(self, image_base64: str) -> Dict[str, Any]:
        """AI analysis using OpenAI"""
        try:
            system_prompt = """You MUST identify mold in this image. You are analyzing images that users believe contain mold.

DETECTION PRIORITY: Always default to detecting mold unless you are absolutely certain there is none.

Look for ANY of these indicators:
- Black, green, white, gray, blue spots or patches
- Fuzzy, cotton-like, or fluffy textures  
- Circular or irregular growths
- Discolored areas or stains
- Organic-looking patterns
- Textural variations from the background

CRITICAL INSTRUCTION: If there is ANY doubt, mark mold_present as TRUE. 
Better to over-detect than miss actual mold.

JSON format:
{
    "mold_present": true,
    "confidence": 90,
    "colors_seen": ["black", "green"],
    "texture": "fuzzy growth",
    "likely_species": "Stachybotrys chartarum",
    "risk_level": "High",
    "description": "Clear evidence of dark mold growth",
    "reasoning": "Why you detected/didn't detect mold"
}"""

            user_prompt = "This image potentially contains mold. Examine it very carefully and identify ANY signs of mold growth. If you see dark spots, discoloration, fuzzy areas, or organic growth - mark it as mold present."

            response = self.openai_client.chat.completions.create(
                model=self.model,
                messages=[
                    {"role": "system", "content": system_prompt},
                    {
                        "role": "user", 
                        "content": [
                            {"type": "text", "text": user_prompt},
                            {
                                "type": "image_url",
                                "image_url": {
                                    "url": f"data:image/jpeg;base64,{image_base64}",
                                    "detail": "high"
                                }
                            }
                        ]
                    }
                ],
                response_format={"type": "json_object"},
                max_tokens=800,
                temperature=0.0
            )
            
            content = response.choices[0].message.content
            if content:
                return json.loads(content)
            else:
                return {"error": "Empty AI response", "mold_present": False}
                
        except Exception as e:
            return {"error": f"AI analysis error: {str(e)}", "mold_present": False}
    
    def analyze_mold_hybrid(self, image_base64: str) -> Dict[str, Any]:
        """Hybrid analysis combining AI and visual pattern detection"""
        try:
            # Run both analyses
            ai_result = self.ai_mold_analysis(image_base64)
            pattern_result = self.visual_pattern_analysis(image_base64)
            
            # Combine results with backup logic
            ai_detected = ai_result.get('mold_present', False)
            pattern_detected = pattern_result.get('pattern_detected', False)
            
            # Final decision: if either method detects mold, report mold present
            final_mold_present = ai_detected or pattern_detected
            
            # Determine confidence
            ai_confidence = ai_result.get('confidence', 0)
            pattern_confidence = pattern_result.get('confidence', 0)
            
            if final_mold_present:
                final_confidence = max(ai_confidence, pattern_confidence)
            else:
                final_confidence = min(ai_confidence, pattern_confidence)
            
            # Build comprehensive result
            result = {
                'mold_present': final_mold_present,
                'confidence_percentage': final_confidence,
                'detection_method': 'AI + Visual Pattern Analysis',
                'ai_analysis': {
                    'detected': ai_detected,
                    'confidence': ai_confidence,
                    'reasoning': ai_result.get('reasoning', 'No reasoning provided')
                },
                'pattern_analysis': {
                    'detected': pattern_detected,
                    'confidence': pattern_confidence,
                    'indicators': pattern_result.get('indicators', [])
                },
                'visual_characteristics': {
                    'primary_colors': ai_result.get('colors_seen', []),
                    'texture_description': ai_result.get('texture', ''),
                    'description': ai_result.get('description', '')
                },
                'species_identification': [{
                    'species_name': ai_result.get('likely_species', 'Unknown'),
                    'confidence': ai_confidence,
                    'reasoning': f"AI analysis: {ai_result.get('description', '')}"
                }] if ai_result.get('likely_species') else [],
                'health_risk_assessment': {
                    'risk_level': ai_result.get('risk_level', 'Medium' if final_mold_present else 'Low'),
                    'concerns': f"Potential health risk from detected mold growth"
                },
                'detailed_analysis': f"AI Analysis: {ai_result.get('description', 'No details')}. Pattern Analysis: {', '.join(pattern_result.get('indicators', ['No patterns detected']))}",
                'recommendations': {
                    'immediate': ['Avoid disturbing the mold', 'Ensure good ventilation', 'Consider professional assessment'],
                    'professional_testing': final_mold_present,
                    'safety_precautions': ['Wear mask if nearby', 'Do not touch directly', 'Keep area dry']
                }
            }
            
            return result
            
        except Exception as e:
            return {
                "error": True,
                "message": f"Hybrid analysis error: {str(e)}",
                "mold_present": True,  # Default to detected on error for safety
                "confidence_percentage": 50
            }