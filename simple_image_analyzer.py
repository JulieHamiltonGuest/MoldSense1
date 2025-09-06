import os
import base64
import json
from io import BytesIO
from PIL import Image
from openai import OpenAI
from typing import Dict, Any, Tuple

class SimpleImageAnalyzer:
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
    
    def analyze_mold_image(self, image_base64: str) -> Dict[str, Any]:
        """Analyze image for mold using OpenAI"""
        try:
            # Ultra-aggressive mold detection prompt
            system_prompt = """You are a mold detection expert. Your job is to identify mold in ANY form - whether it's from lab samples, stock photos, or real-world images.

DETECTION RULES:
1. If you see ANY organic matter, fuzzy textures, discolored spots, or unusual growths → mold_present = true
2. If you see black, green, white, gray, blue, or yellow patches → mold_present = true  
3. If you see any circular growths, fuzzy areas, or textural variations → mold_present = true
4. If you see anything that could remotely be fungal growth → mold_present = true
5. When in doubt, always say mold IS present rather than missing it

Look for these indicators:
- Fuzzy, cotton-like, or fluffy textures
- Dark spots, colored patches, discoloration
- Circular or irregular growths
- Hair-like filaments or web patterns
- Powdery or dusty surfaces
- Any organic-looking growth patterns

CRITICAL: Be extremely sensitive. It's better to detect mold when there isn't any than to miss mold that's actually there.

Return JSON format:
{
    "mold_present": true/false,
    "confidence": 95,
    "colors_seen": ["list all colors"],
    "texture": "describe texture",
    "likely_species": "species or Mixed species",
    "risk_level": "High/Medium/Low", 
    "description": "detailed visual analysis",
    "reasoning": "why you think this is/isn't mold"
}"""

            user_prompt = "Examine this image very carefully for ANY signs of mold, fungus, or organic growth. Look at every part of the image. If you see anything that could be mold - fuzzy areas, discolored spots, organic growth patterns - mark it as mold present. Be very sensitive in your detection."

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
                result = json.loads(content)
                
                # Add debugging info and normalize the result format
                normalized_result = {
                    'mold_present': result.get('mold_present', False),
                    'confidence_percentage': result.get('confidence', 0),
                    'visual_characteristics': {
                        'primary_colors': result.get('colors_seen', []),
                        'texture_description': result.get('texture', ''),
                        'description': result.get('description', '')
                    },
                    'species_identification': [{
                        'species_name': result.get('likely_species', 'Unknown'),
                        'confidence': result.get('confidence', 0),
                        'reasoning': f"Based on visual characteristics: {result.get('description', '')}"
                    }] if result.get('likely_species') else [],
                    'health_risk_assessment': {
                        'risk_level': result.get('risk_level', 'Unknown'),
                        'concerns': f"Potential health risk from {result.get('likely_species', 'unknown mold')}"
                    },
                    'detailed_analysis': result.get('description', ''),
                    'ai_reasoning': result.get('reasoning', 'No reasoning provided'),
                    'debug_info': {
                        'raw_ai_response': str(result),
                        'colors_detected': result.get('colors_seen', []),
                        'texture_analysis': result.get('texture', '')
                    },
                    'recommendations': {
                        'immediate': ['Avoid disturbing the mold', 'Ensure good ventilation'],
                        'professional_testing': True if result.get('mold_present', False) else False,
                        'safety_precautions': ['Wear mask if nearby', 'Do not touch directly']
                    }
                }
                
                return normalized_result
            else:
                raise Exception("Empty response from AI")
                
        except Exception as e:
            return {
                "error": True,
                "message": f"Analysis error: {str(e)}",
                "mold_present": False,
                "confidence_percentage": 0
            }