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
            # Simple, direct prompt for mold detection
            system_prompt = """You are an expert at identifying mold and fungi in images. 

Look at this image carefully and determine:
1. Is there any mold, fungus, or microbial growth visible?
2. What colors and textures do you see?
3. What species might this be?

Respond with a JSON object in exactly this format:
{
    "mold_present": true/false,
    "confidence": 85,
    "colors_seen": ["black", "green"],
    "texture": "fuzzy and velvety",
    "likely_species": "Aspergillus niger",
    "risk_level": "Medium",
    "description": "I can see dark colored fuzzy growth..."
}

Be thorough in your analysis. If you see ANY organic growth, discoloration, or unusual textures, it's likely mold."""

            user_prompt = "Analyze this image for mold or fungal growth. Look carefully at all areas of the image."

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
                temperature=0.1
            )
            
            content = response.choices[0].message.content
            if content:
                result = json.loads(content)
                
                # Normalize the result format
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