import os
import base64
import json
from io import BytesIO
from PIL import Image
from openai import OpenAI
from typing import Dict, Any, Tuple
from mold_database import MoldDatabase

class ImageMoldAnalyzer:
    def __init__(self):
        self.openai_client = OpenAI(api_key=os.environ.get("OPENAI_API_KEY"))
        self.mold_db = MoldDatabase()
        
        # the newest OpenAI model is "gpt-5" which was released August 7, 2025.
        # do not change this unless explicitly requested by the user
        self.model = "gpt-5"
        
    def preprocess_image(self, image_file) -> Tuple[str, Dict[str, Any]]:
        """
        Preprocess uploaded image and convert to base64 for OpenAI analysis
        """
        try:
            # Open and process the image
            image = Image.open(image_file)
            
            # Get image metadata
            image_info = {
                'width': image.width,
                'height': image.height,
                'format': image.format,
                'mode': image.mode,
                'size_mb': len(image_file.getvalue()) / (1024 * 1024)
            }
            
            # Resize if too large (max 2048x2048 for OpenAI)
            max_size = 2048
            if image.width > max_size or image.height > max_size:
                image.thumbnail((max_size, max_size), Image.Resampling.LANCZOS)
                image_info['resized'] = True
            else:
                image_info['resized'] = False
            
            # Convert to RGB if necessary
            if image.mode != 'RGB':
                image = image.convert('RGB')
            
            # Convert to base64
            buffer = BytesIO()
            image.save(buffer, format='JPEG', quality=85)
            image_base64 = base64.b64encode(buffer.getvalue()).decode('utf-8')
            
            return image_base64, image_info
            
        except Exception as e:
            raise Exception(f"Error processing image: {str(e)}")
    
    def analyze_mold_image(self, image_base64: str, context: Dict[str, Any] = None) -> Dict[str, Any]:
        """
        Analyze mold image using OpenAI vision model and existing database
        """
        try:
            # Get all known mold species for context
            all_species = self.mold_db.get_all_species()
            species_list = []
            for species_name, species_data in all_species.items():
                species_list.append({
                    'name': species_data['common_name'],
                    'scientific_name': species_name,
                    'colors': species_data['characteristics']['colors'],
                    'textures': species_data['characteristics']['textures'],
                    'description': species_data['description']
                })
            
            # Create comprehensive prompt for mold analysis
            system_prompt = f"""You are an expert mycologist with extensive experience analyzing mold samples from DIY growth kits and petri dishes.

CRITICAL: You are analyzing images from DIY MOLD GROWTH KITS - these are specifically designed to cultivate mold, so if you see ANY fungal growth, organic material, fuzzy textures, colored spots, or microbial colonies, it is LIKELY mold.

Look carefully for:
- Fuzzy, powdery, or velvety textures 
- Colored growths (black, green, white, gray, blue, yellow, pink)
- Circular or irregular colonies
- Thread-like structures (hyphae)
- Spore formations
- Any microbial growth patterns
- Discoloration on growth medium

Be SENSITIVE to detecting mold - err on the side of detection rather than missing it. If you see organic growth of any kind in a DIY mold kit, it's very likely mold.

Provide a detailed JSON response:
{{
    "mold_present": boolean (be liberal in detection - if there's any doubt, say true),
    "confidence_percentage": number (0-100),
    "visual_characteristics": {{
        "primary_colors": ["color1", "color2"],
        "texture_description": "detailed texture description",
        "growth_pattern": "description of how it's growing",
        "colony_size": "estimated size",
        "colony_shape": "circular, irregular, etc"
    }},
    "species_identification": [
        {{
            "species_name": "Common Name",
            "scientific_name": "Scientific Name",
            "confidence": number (0-100),
            "reasoning": "why this species matches the visual characteristics"
        }}
    ],
    "health_risk_assessment": {{
        "risk_level": "Low/Medium/High",
        "concerns": "specific health concerns based on identified species"
    }},
    "detailed_analysis": "comprehensive description of what you observe in the image - describe ALL growths, colors, textures",
    "recommendations": {{
        "immediate": ["action1", "action2"],
        "professional_testing": boolean,
        "safety_precautions": ["precaution1", "precaution2"]
    }}
}}

Known mold species database:
{json.dumps(species_list, indent=2)}

REMEMBER: This is from a DIY MOLD GROWTH KIT - be sensitive to mold detection. Any organic growth is likely mold."""

            user_prompt = """Analyze this image from a DIY mold growth kit. This sample was specifically grown to cultivate mold, so look carefully for ANY signs of fungal growth, even if subtle.

Look for:
- Any fuzzy, powdery, or unusual textures
- Any colored growths or spots (even faint ones)
- Any organic material or colonies growing
- Any discoloration or patterns on the growth medium

Be thorough in your analysis and provide detailed visual identification. If you see ANY organic growth in this DIY mold kit, it's very likely mold."""
            
            # Add context if provided
            if context:
                user_prompt += f"\n\nAdditional context: {str(context)}"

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
                max_tokens=1500,
                temperature=0.1
            )
            
            # Parse the JSON response
            content = response.choices[0].message.content
            if content:
                analysis_result = json.loads(content)
            else:
                raise Exception("Empty response from OpenAI")
            
            # Enhance with database information
            enhanced_result = self._enhance_with_database_info(analysis_result)
            
            return enhanced_result
            
        except Exception as e:
            return {
                "error": True,
                "message": f"Error analyzing image: {str(e)}",
                "mold_present": False,
                "confidence_percentage": 0
            }
    
    def _enhance_with_database_info(self, ai_result: Dict[str, Any]) -> Dict[str, Any]:
        """
        Enhance AI analysis with detailed database information
        """
        if not ai_result.get('species_identification'):
            return ai_result
        
        enhanced_species = []
        for species in ai_result['species_identification']:
            scientific_name = species.get('scientific_name', '')
            
            # Get detailed info from database
            db_info = self.mold_db.get_species_by_name(scientific_name)
            
            if db_info:
                enhanced_species.append({
                    'name': species['species_name'],
                    'scientific_name': scientific_name,
                    'confidence': species['confidence'],
                    'reasoning': species['reasoning'],
                    'description': db_info['description'],
                    'health_concerns': db_info['health_concerns'],
                    'common_locations': ', '.join(db_info['characteristics']['preferred_locations']),
                    'characteristics': db_info['characteristics'],
                    'appearance': f"Colors: {', '.join(db_info['characteristics']['colors'])}, "
                               f"Texture: {', '.join(db_info['characteristics']['textures'])}"
                })
            else:
                enhanced_species.append(species)
        
        ai_result['species_identification'] = enhanced_species
        return ai_result
    
    def generate_image_analysis_report(self, analysis_result: Dict[str, Any], image_info: Dict[str, Any]) -> str:
        """
        Generate a comprehensive report for image-based mold analysis
        """
        from datetime import datetime
        
        report_lines = []
        
        # Header
        report_lines.append("MOLD IMAGE ANALYSIS REPORT")
        report_lines.append("=" * 60)
        report_lines.append(f"Generated on: {datetime.now().strftime('%B %d, %Y at %I:%M %p')}")
        report_lines.append("")
        
        # Image Information
        report_lines.append("IMAGE INFORMATION:")
        report_lines.append("-" * 20)
        report_lines.append(f"Dimensions: {image_info.get('width', 'Unknown')} x {image_info.get('height', 'Unknown')} pixels")
        report_lines.append(f"File Size: {image_info.get('size_mb', 0):.2f} MB")
        report_lines.append(f"Format: {image_info.get('format', 'Unknown')}")
        if image_info.get('resized'):
            report_lines.append("Note: Image was resized for analysis")
        report_lines.append("")
        
        # Analysis Results
        if analysis_result.get('error'):
            report_lines.append("ANALYSIS ERROR:")
            report_lines.append(f"Error: {analysis_result['message']}")
            return "\n".join(report_lines)
        
        # Mold Presence
        report_lines.append("MOLD PRESENCE DETECTION:")
        report_lines.append("-" * 30)
        report_lines.append(f"Result: {'MOLD DETECTED' if analysis_result.get('mold_present') else 'NO MOLD DETECTED'}")
        report_lines.append(f"Confidence: {analysis_result.get('confidence_percentage', 0)}%")
        report_lines.append("")
        
        if analysis_result.get('mold_present'):
            # Visual Characteristics
            visual_chars = analysis_result.get('visual_characteristics', {})
            report_lines.append("VISUAL CHARACTERISTICS:")
            report_lines.append("-" * 25)
            report_lines.append(f"Primary Colors: {', '.join(visual_chars.get('primary_colors', []))}")
            report_lines.append(f"Texture: {visual_chars.get('texture_description', 'Not specified')}")
            report_lines.append(f"Growth Pattern: {visual_chars.get('growth_pattern', 'Not specified')}")
            report_lines.append(f"Colony Size: {visual_chars.get('colony_size', 'Not specified')}")
            report_lines.append(f"Colony Shape: {visual_chars.get('colony_shape', 'Not specified')}")
            report_lines.append("")
            
            # Detailed Analysis
            if analysis_result.get('detailed_analysis'):
                report_lines.append("DETAILED OBSERVATION:")
                report_lines.append("-" * 22)
                report_lines.append(analysis_result['detailed_analysis'])
                report_lines.append("")
            
            # Species Identification
            species_list = analysis_result.get('species_identification', [])
            if species_list:
                report_lines.append("SPECIES IDENTIFICATION:")
                report_lines.append("-" * 25)
                for i, species in enumerate(species_list[:3], 1):
                    report_lines.append(f"{i}. {species.get('name', 'Unknown')} ({species.get('scientific_name', 'Unknown')})")
                    report_lines.append(f"   Confidence: {species.get('confidence', 0)}%")
                    if species.get('reasoning'):
                        report_lines.append(f"   Reasoning: {species['reasoning']}")
                    if species.get('health_concerns'):
                        report_lines.append(f"   Health Concerns: {species['health_concerns']}")
                    report_lines.append("")
            
            # Health Risk Assessment
            health_risk = analysis_result.get('health_risk_assessment', {})
            if health_risk:
                report_lines.append("HEALTH RISK ASSESSMENT:")
                report_lines.append("-" * 26)
                report_lines.append(f"Risk Level: {health_risk.get('risk_level', 'Unknown')}")
                if health_risk.get('concerns'):
                    report_lines.append(f"Concerns: {health_risk['concerns']}")
                report_lines.append("")
            
            # Recommendations
            recommendations = analysis_result.get('recommendations', {})
            if recommendations:
                report_lines.append("RECOMMENDATIONS:")
                report_lines.append("-" * 18)
                
                immediate = recommendations.get('immediate', [])
                if immediate:
                    report_lines.append("Immediate Actions:")
                    for action in immediate:
                        report_lines.append(f"• {action}")
                    report_lines.append("")
                
                safety = recommendations.get('safety_precautions', [])
                if safety:
                    report_lines.append("Safety Precautions:")
                    for precaution in safety:
                        report_lines.append(f"• {precaution}")
                    report_lines.append("")
                
                if recommendations.get('professional_testing'):
                    report_lines.append("Professional testing is recommended for accurate species confirmation.")
                    report_lines.append("")
        
        # Footer
        report_lines.append("=" * 60)
        report_lines.append("IMPORTANT DISCLAIMER:")
        report_lines.append("This analysis is for preliminary assessment only. For health")
        report_lines.append("concerns or definitive identification, consult a certified")
        report_lines.append("mycologist or professional mold inspector.")
        report_lines.append("")
        report_lines.append("End of Report")
        
        return "\n".join(report_lines)