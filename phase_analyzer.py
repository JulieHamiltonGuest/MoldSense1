import os
import json
from openai import OpenAI
from datetime import datetime
from typing import Dict, Any
from enhanced_mold_database_v2 import EnhancedMoldDatabaseV2
from reference_image_matcher import ReferenceImageMatcher

class PhaseAnalyzer:
    def __init__(self):
        self.openai_client = OpenAI(api_key=os.environ.get("OPENAI_API_KEY"))
        # the newest OpenAI model is "gpt-5" which was released August 7, 2025.
        # do not change this unless explicitly requested by the user
        self.model = "gpt-5"
        self.mold_db = EnhancedMoldDatabaseV2()
        self.image_matcher = ReferenceImageMatcher()
    
    def phase_one_microbiologist(self, user_input: str) -> Dict[str, Any]:
        """Phase 1: Microbiologist analysis"""
        prompt = f"""
        You are a microbiologist specializing in mold. Analyze this description of a sample:
        {user_input}

        Step 1: Determine if mold is present (Yes/No).
        Step 2: If yes, identify the likely type/species.
        Step 3: Provide an easy-to-understand explanation for a homeowner.
        Step 4: Suggest next steps (cleaning, professional testing, sending to lab).
        
        Respond in JSON format:
        {{
            "mold_present": true/false,
            "likely_species": "species name",
            "homeowner_explanation": "simple explanation",
            "next_steps": ["step1", "step2"],
            "confidence": 85
        }}
        """
        
        try:
            response = self.openai_client.chat.completions.create(
                model=self.model,
                messages=[{"role": "user", "content": prompt}],
                response_format={"type": "json_object"},
                temperature=0.1
            )
            return json.loads(response.choices[0].message.content)
        except Exception as e:
            return {"error": f"Phase 1 error: {str(e)}", "mold_present": False}
    
    def phase_two_visual_expert(self, image_base64: str) -> Dict[str, Any]:
        """Phase 2: Environmental mold expert visual analysis"""
        
        # Get database species info for reference
        high_risk_species = ['Aspergillus', 'Stachybotrys', 'Alternaria']
        
        prompt = f"""
        You are an environmental mold expert with access to a comprehensive database of 16 common household molds. 
        A user uploaded a photo of suspected mold. Analyze the visual features carefully.
        
        Common household molds to consider:
        HIGH RISK: {', '.join(high_risk_species)} 
        MEDIUM RISK: Penicillium, Cladosporium, Trichoderma, Curvularia, Ulocladium, Epicoccum, Wallemia
        LOW RISK: Mucor, Rhizopus, Aureobasidium, Scopulariopsis
        
        Look for these specific characteristics:
        - Aspergillus: black/green/yellow powdery colonies
        - Stachybotrys: black slimy/powdery on cellulose materials  
        - Penicillium: blue-green velvety brush-like patterns
        - Alternaria: dark brown/black woolly large spores
        - Cladosporium: dark green/brown velvety on surfaces
        - Chaetomium: gray/brown cottony on water-damaged materials
        - Wallemia: brown/orange dry powdery, very small colonies
        
        CRITICAL INSTRUCTION: If you can identify ANY mold species or see ANY organic growth patterns, YOU MUST mark mold_detected as TRUE. 
        It is impossible to identify a mold species without mold being present.
        
        Respond in JSON format:
        {{
            "mold_detected": true/false,
            "visual_features": {{
                "primary_colors": ["black", "green"],
                "secondary_colors": ["brown", "white"],
                "texture_description": "fuzzy and velvety",
                "growth_pattern": "circular colonies with radiating patterns",
                "surface_type": "drywall",
                "colony_size": "small/medium/large",
                "distribution": "scattered/clustered/extensive"
            }},
            "likely_genera": ["Aspergillus", "Penicillium"],
            "simple_explanation": "I can see dark fuzzy growth consistent with mold...",
            "next_steps": ["immediate actions", "professional steps"],
            "confidence": 90
        }}
        """
        
        try:
            response = self.openai_client.chat.completions.create(
                model=self.model,
                messages=[
                    {
                        "role": "user", 
                        "content": [
                            {"type": "text", "text": prompt},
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
                temperature=0.1
            )
            return json.loads(response.choices[0].message.content)
        except Exception as e:
            return {"error": f"Phase 2 error: {str(e)}", "mold_detected": False}
    
    def phase_three_diagnostics(self, analysis_data: Dict[str, Any]) -> Dict[str, Any]:
        """Phase 3: Mold diagnostics expert interpretation"""
        prompt = f"""
        You are an expert in mold diagnostics. Interpret the following analysis results: 
        {json.dumps(analysis_data, indent=2)}

        Explain in plain language:
        1. Presence/absence of mold.
        2. Possible mold categories (e.g., Aspergillus, Penicillium, Cladosporium, Stachybotrys).
        3. Potential health concerns.
        4. Recommended actions.
        
        Respond in JSON format:
        {{
            "mold_presence": true/false,
            "mold_categories": ["Aspergillus", "Penicillium"],
            "health_concerns": "explanation of health risks",
            "recommended_actions": ["action1", "action2"],
            "risk_level": "Low/Medium/High"
        }}
        """
        
        try:
            response = self.openai_client.chat.completions.create(
                model=self.model,
                messages=[{"role": "user", "content": prompt}],
                response_format={"type": "json_object"},
                temperature=0.1
            )
            return json.loads(response.choices[0].message.content)
        except Exception as e:
            return {"error": f"Phase 3 error: {str(e)}", "mold_presence": False}
    
    def phase_four_supportive_guide(self, user_concerns: str, analysis_results: Dict[str, Any]) -> Dict[str, Any]:
        """Phase 4: Supportive home health guide"""
        prompt = f"""
        You are a supportive home health guide. 
        A user is worried about mold. Their concerns: {user_concerns}
        Analysis results: {json.dumps(analysis_results, indent=2)}
        
        Respond in a friendly, reassuring way. Give them:
        - An easy-to-read interpretation
        - A short health/safety tip
        - Encouragement
        
        Respond in JSON format:
        {{
            "interpretation": "friendly explanation",
            "health_safety_tip": "practical advice",
            "encouragement": "reassuring message"
        }}
        """
        
        try:
            response = self.openai_client.chat.completions.create(
                model=self.model,
                messages=[{"role": "user", "content": prompt}],
                temperature=0.3
            )
            return json.loads(response.choices[0].message.content)
        except Exception as e:
            return {"error": f"Phase 4 error: {str(e)}"}
    
    def phase_five_structured_report(self, all_results: Dict[str, Any]) -> str:
        """Phase 5: Create structured report"""
        try:
            mold_present = (
                all_results.get('phase1', {}).get('mold_present', False) or
                all_results.get('phase2', {}).get('mold_detected', False) or
                all_results.get('phase3', {}).get('mold_presence', False)
            )
            
            likely_species = (
                all_results.get('phase1', {}).get('likely_species') or
                ', '.join(all_results.get('phase3', {}).get('mold_categories', ['Unknown']))
            )
            
            risk_level = all_results.get('phase3', {}).get('risk_level', 'Medium' if mold_present else 'Low')
            
            next_steps = (
                all_results.get('phase1', {}).get('next_steps', []) +
                all_results.get('phase2', {}).get('next_steps', []) +
                all_results.get('phase3', {}).get('recommended_actions', [])
            )
            
            # Remove duplicates while preserving order
            unique_steps = []
            for step in next_steps:
                if step not in unique_steps:
                    unique_steps.append(step)
            
            report = f"""
MOLD ANALYSIS REPORT
===================
Sample ID: IMG_{datetime.now().strftime('%Y%m%d_%H%M%S')}
Date: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}

ANALYSIS RESULTS:
Mold Presence: {'Yes' if mold_present else 'No'}
Likely Species: {likely_species}
Risk Level: {risk_level}

VISUAL CHARACTERISTICS:
{json.dumps(all_results.get('phase2', {}).get('visual_features', {}), indent=2)}

EXPERT ANALYSIS:
{all_results.get('phase1', {}).get('homeowner_explanation', 'No explanation available')}

HEALTH ASSESSMENT:
{all_results.get('phase3', {}).get('health_concerns', 'No specific health concerns identified')}

RECOMMENDED NEXT STEPS:
{chr(10).join([f"• {step}" for step in unique_steps[:5]])}

SUPPORTIVE GUIDANCE:
{all_results.get('phase4', {}).get('interpretation', '')}

SAFETY TIP:
{all_results.get('phase4', {}).get('health_safety_tip', 'Always wear protective equipment when dealing with suspected mold.')}

DISCLAIMER: This analysis is for informational purposes only. For definitive identification and health assessments, consult a certified mold professional or mycologist.
            """
            
            return report.strip()
            
        except Exception as e:
            return f"Report generation error: {str(e)}"
    
    def complete_analysis(self, image_base64: str = None, text_description: str = "", user_concerns: str = "") -> Dict[str, Any]:
        """Run complete 5-phase analysis"""
        results = {}
        
        # Phase 1: Microbiologist analysis (if text description provided)
        if text_description:
            results['phase1'] = self.phase_one_microbiologist(text_description)
        
        # Phase 2: Visual expert analysis (if image provided)
        if image_base64:
            results['phase2'] = self.phase_two_visual_expert(image_base64)
        
        # Phase 3: Diagnostics expert (combines previous results)
        phase3_input = {
            'phase1_results': results.get('phase1', {}),
            'phase2_results': results.get('phase2', {})
        }
        results['phase3'] = self.phase_three_diagnostics(phase3_input)
        
        # Phase 4: Supportive guide
        if user_concerns:
            results['phase4'] = self.phase_four_supportive_guide(user_concerns, results)
        
        # Phase 5: Structured report
        results['final_report'] = self.phase_five_structured_report(results)
        
        # Enhanced species identification using database AND reference images
        species_matches = []
        phase2_results = results.get('phase2', {})
        
        # Visual pattern matching with reference images
        reference_matches = []
        if image_base64:
            reference_matches = self.image_matcher.compare_with_references(image_base64)
        
        # Database-based matching
        database_matches = []
        if phase2_results.get('visual_features'):
            visual_features = phase2_results['visual_features']
            colors = visual_features.get('primary_colors', []) + visual_features.get('secondary_colors', [])
            texture = visual_features.get('texture_description', '')
            growth_pattern = visual_features.get('growth_pattern', '')
            
            database_matches = self.mold_db.identify_species_by_characteristics(colors, texture, growth_pattern)
        
        # Combine database and reference image results
        combined_species = {}
        
        # Add database matches
        for match in database_matches[:3]:
            species_key = match['genus']
            combined_species[species_key] = {
                'species_name': f"{match['genus']} {match['species']}",
                'confidence': match['confidence'],
                'reasoning': match['reasoning'],
                'risk_level': match['risk_level'],
                'health_effects': match['health_effects'],
                'method': 'Database characteristics'
            }
        
        # Add reference image matches (boost confidence if also in database)
        for ref_match in reference_matches[:3]:
            species_key = ref_match['species']
            ref_confidence = int(ref_match['similarity_score'] * 100)
            
            if species_key in combined_species:
                # Boost confidence if both methods agree
                combined_species[species_key]['confidence'] = min(95, 
                    combined_species[species_key]['confidence'] + ref_confidence // 2)
                combined_species[species_key]['method'] = 'Database + Reference Image Match'
                combined_species[species_key]['reference_match'] = ref_match.get('matching_features', [])
            else:
                # Add new species from reference matching
                combined_species[species_key] = {
                    'species_name': species_key,
                    'confidence': ref_confidence,
                    'reasoning': f"Visual similarity to reference image: {', '.join(ref_match.get('matching_features', []))}",
                    'risk_level': self.mold_db.get_species_info(species_key).get('risk_level', 'Unknown'),
                    'health_effects': self.mold_db.get_species_info(species_key).get('health_effects', 'Unknown'),
                    'method': 'Reference Image Match',
                    'reference_match': ref_match.get('matching_features', [])
                }
        
        # Convert to list and sort by confidence
        species_matches = list(combined_species.values())
        species_matches.sort(key=lambda x: x['confidence'], reverse=True)
        
        # Create unified result format with logical consistency
        # If species are identified, mold MUST be present
        species_identified = len(species_matches) > 0 and any(match['confidence'] > 30 for match in species_matches)
        
        mold_detected = (
            results.get('phase1', {}).get('mold_present', False) or
            results.get('phase2', {}).get('mold_detected', False) or
            results.get('phase3', {}).get('mold_presence', False) or
            species_identified  # If we identified species, mold is definitely present
        )
        
        # Analyze health risk based on identified species
        identified_genera = []
        for match in species_matches[:3]:
            # Extract genus from species name
            species_name = match.get('species_name', '')
            if ' ' in species_name:
                genus = species_name.split()[0]
                identified_genera.append(genus)
        
        health_risk = self.mold_db.analyze_health_risk(identified_genera)
        
        # Determine overall risk level from the highest risk species identified
        overall_risk = 'Low'
        if species_matches:
            highest_risk_match = max(species_matches, key=lambda x: 
                {'High': 3, 'Medium': 2, 'Low': 1}.get(x.get('risk_level', 'Low'), 1))
            overall_risk = highest_risk_match.get('risk_level', 'Low')
        
        # Calculate normalized confidence scores
        main_confidence = max(
            results.get('phase1', {}).get('confidence', 0),
            results.get('phase2', {}).get('confidence', 0)
        )
        
        # If species were identified but AI confidence is low, boost the main confidence
        if species_matches and main_confidence < 50:
            main_confidence = max(main_confidence, species_matches[0]['confidence'])
        
        # Normalize species confidence scores to sum to 100%
        if len(species_matches) > 1:
            total_species_confidence = sum(match['confidence'] for match in species_matches)
            if total_species_confidence > 100:
                # Normalize to 100% while maintaining relative proportions
                for i, match in enumerate(species_matches):
                    if i == 0:  # Primary match gets at least 60%
                        species_matches[i]['confidence'] = max(60, int((match['confidence'] / total_species_confidence) * 100))
                    else:  # Secondary matches get remaining percentage, distributed proportionally
                        remaining_percent = 100 - species_matches[0]['confidence']
                        secondary_total = total_species_confidence - species_matches[0]['confidence']
                        if secondary_total > 0:
                            species_matches[i]['confidence'] = int((match['confidence'] / secondary_total) * remaining_percent)
                        else:
                            species_matches[i]['confidence'] = max(5, int(remaining_percent / (len(species_matches) - 1)))
        
        unified_result = {
            'mold_present': mold_detected,
            'confidence_percentage': main_confidence,
            'detection_method': '5-Phase Expert Analysis with Database Matching',
            'detailed_analysis': results.get('phase1', {}).get('homeowner_explanation', '') + " " + results.get('phase2', {}).get('simple_explanation', ''),
            'visual_characteristics': results.get('phase2', {}).get('visual_features', {}),
            'species_identification': species_matches,
            'database_analysis': {
                'top_matches': identified_genera,
                'health_risk_assessment': health_risk,
                'confidence_distribution': [f"{match['species_name']}: {match['confidence']}%" for match in species_matches[:3]]
            },
            'health_risk_assessment': {
                'risk_level': overall_risk if mold_detected else 'Low',
                'concerns': results.get('phase3', {}).get('health_concerns', 'No specific concerns'),
                'allergenic_concerns': health_risk.get('allergenic_concerns', []),
                'toxic_concerns': health_risk.get('toxic_concerns', []),
                'database_risk_info': [f"{match['species_name']}: {match.get('risk_level', 'Unknown')} risk" for match in species_matches[:3]]
            },
            'recommendations': {
                'immediate': results.get('phase1', {}).get('next_steps', [])[:3],
                'professional_testing': mold_detected,
                'safety_precautions': ['Wear protective equipment', 'Ensure good ventilation', 'Avoid disturbing the mold']
            },
            'phase_results': results
        }
        
        return unified_result