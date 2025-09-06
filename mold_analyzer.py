import re
from typing import Dict, List, Any
from mold_database import MoldDatabase

class MoldAnalyzer:
    def __init__(self):
        self.mold_db = MoldDatabase()
        
        # Keywords that strongly indicate mold presence
        self.mold_keywords = {
            'color_indicators': ['black', 'green', 'white', 'gray', 'grey', 'blue', 'yellow', 'orange', 'pink'],
            'texture_indicators': ['fuzzy', 'fluffy', 'powdery', 'slimy', 'velvety', 'cottony', 'woolly'],
            'smell_indicators': ['musty', 'earthy', 'stale', 'damp', 'moldy', 'sour', 'sweet'],
            'growth_indicators': ['growing', 'spreading', 'patches', 'spots', 'stains', 'discoloration'],
            'moisture_indicators': ['damp', 'wet', 'humid', 'moisture', 'leak', 'condensation', 'water damage'],
            'texture_descriptors': ['hair-like', 'thread-like', 'circular', 'irregular', 'clustered']
        }
        
        # Keywords that suggest specific mold types
        self.species_keywords = {
            'Stachybotrys chartarum': ['black', 'dark', 'slimy', 'wet', 'water damage', 'cellulose'],
            'Aspergillus niger': ['black', 'powdery', 'dry', 'dusty'],
            'Aspergillus fumigatus': ['blue', 'green', 'gray', 'powdery'],
            'Penicillium': ['blue', 'green', 'powdery', 'cheese-like'],
            'Cladosporium': ['dark', 'olive', 'brown', 'velvety', 'fabric', 'carpet'],
            'Alternaria': ['dark', 'black', 'velvety', 'chain-like'],
            'Chaetomium': ['white', 'gray', 'cottony', 'musty', 'cellulose', 'paper'],
            'Fusarium': ['pink', 'red', 'white', 'water damage', 'humid'],
            'Aureobasidium': ['pink', 'black', 'slimy', 'yeast-like'],
            'Trichoderma': ['green', 'white', 'fast-growing', 'aggressive']
        }
    
    def analyze_sample(self, context: Dict[str, Any]) -> Dict[str, Any]:
        """
        Performs complete 4-step mold analysis
        """
        description = context['description'].lower()
        
        # Step 1: Determine mold presence
        step1_results = self._step1_mold_presence(description, context)
        
        results = {
            'step1': step1_results,
            'step2': {'identified_species': []},
            'step3': {'explanation': '', 'health_implications': '', 'urgency_level': 'Low'},
            'step4': {'recommendations': {'immediate': [], 'short_term': [], 'long_term': []}, 
                     'professional_testing_recommended': False, 'testing_rationale': '', 'risk_level': 'Low'}
        }
        
        # Only proceed if mold is likely present
        if step1_results['mold_present']:
            # Step 2: Species identification
            results['step2'] = self._step2_species_identification(description, context)
            
            # Step 3: Homeowner explanation
            results['step3'] = self._step3_homeowner_explanation(results['step1'], results['step2'], context)
            
            # Step 4: Recommendations
            results['step4'] = self._step4_recommendations(results['step1'], results['step2'], results['step3'], context)
        
        return results
    
    def _step1_mold_presence(self, description: str, context: Dict[str, Any]) -> Dict[str, Any]:
        """
        Step 1: Determine if mold is present
        """
        detected_keywords = []
        confidence_score = 0
        
        # Check for mold indicators
        for category, keywords in self.mold_keywords.items():
            for keyword in keywords:
                if keyword in description:
                    detected_keywords.append(keyword)
                    if category == 'color_indicators':
                        confidence_score += 15
                    elif category == 'texture_indicators':
                        confidence_score += 20
                    elif category == 'smell_indicators':
                        confidence_score += 25
                    elif category == 'growth_indicators':
                        confidence_score += 10
                    elif category == 'moisture_indicators':
                        confidence_score += 15
        
        # Additional context scoring
        if context.get('moisture_level') in ['Moderately Wet', 'Very Wet', 'Standing Water']:
            confidence_score += 20
        elif context.get('moisture_level') == 'Slightly Damp':
            confidence_score += 10
        
        if context.get('location_type') in ['Bathroom', 'Basement']:
            confidence_score += 10
        
        if context.get('health_concerns'):
            confidence_score += 15
        
        # Pattern matching for common mold descriptions
        mold_patterns = [
            r'(black|dark).*(spot|patch|stain|growth)',
            r'(green|blue).*(fuzz|powder)',
            r'(white|gray).*(cotton|wool|hair)',
            r'musty.*(smell|odor)',
            r'(growing|spreading).*(wall|ceiling|corner)'
        ]
        
        for pattern in mold_patterns:
            if re.search(pattern, description):
                confidence_score += 20
                break
        
        # Cap confidence at 95%
        confidence_score = min(confidence_score, 95)
        
        # Determine if mold is present (threshold: 40%)
        mold_present = confidence_score >= 40
        
        # Generate reasoning
        if mold_present:
            reasoning = f"Description contains {len(detected_keywords)} indicators commonly associated with mold growth"
            if context.get('moisture_level') in ['Moderately Wet', 'Very Wet', 'Standing Water']:
                reasoning += ", and high moisture conditions are present"
            if context.get('location_type') in ['Bathroom', 'Basement']:
                reasoning += f", and the {context['location_type'].lower()} location is prone to mold growth"
        else:
            reasoning = "Description lacks clear indicators typically associated with mold growth"
        
        return {
            'mold_present': mold_present,
            'confidence': confidence_score,
            'detected_keywords': detected_keywords,
            'reasoning': reasoning
        }
    
    def _step2_species_identification(self, description: str, context: Dict[str, Any]) -> Dict[str, Any]:
        """
        Step 2: Identify likely mold species
        """
        species_scores = {}
        
        # Get all mold species from database
        all_species = self.mold_db.get_all_species()
        
        for species_name, species_data in all_species.items():
            score = 0
            
            # Check species-specific keywords
            if species_name in self.species_keywords:
                for keyword in self.species_keywords[species_name]:
                    if keyword in description:
                        score += 20
            
            # Check characteristics matching
            characteristics = species_data.get('characteristics', {})
            
            # Color matching
            colors = characteristics.get('colors', [])
            for color in colors:
                if color.lower() in description:
                    score += 15
            
            # Texture matching
            textures = characteristics.get('textures', [])
            for texture in textures:
                if texture.lower() in description:
                    score += 15
            
            # Location preference matching
            preferred_locations = characteristics.get('preferred_locations', [])
            location_type = context.get('location_type', '').lower()
            for location in preferred_locations:
                if location.lower() in location_type or location.lower() in description:
                    score += 10
            
            # Moisture preference matching
            moisture_preference = characteristics.get('moisture_preference', '')
            moisture_level = context.get('moisture_level', '')
            if moisture_preference == 'high' and moisture_level in ['Moderately Wet', 'Very Wet', 'Standing Water']:
                score += 15
            elif moisture_preference == 'moderate' and moisture_level in ['Slightly Damp', 'Moderately Wet']:
                score += 10
            
            if score > 0:
                species_scores[species_name] = score
        
        # Sort species by score and return top candidates
        sorted_species = sorted(species_scores.items(), key=lambda x: x[1], reverse=True)
        
        identified_species = []
        for species_name, score in sorted_species[:5]:  # Top 5 candidates
            species_data = all_species[species_name]
            confidence = min(score, 85)  # Cap individual species confidence at 85%
            
            identified_species.append({
                'name': species_data['common_name'],
                'scientific_name': species_name,
                'confidence': confidence,
                'description': species_data['description'],
                'common_locations': ', '.join(species_data['characteristics']['preferred_locations']),
                'health_concerns': species_data['health_concerns'],
                'appearance': f"Colors: {', '.join(species_data['characteristics']['colors'])}, "
                           f"Texture: {', '.join(species_data['characteristics']['textures'])}"
            })
        
        return {
            'identified_species': identified_species
        }
    
    def _step3_homeowner_explanation(self, step1: Dict, step2: Dict, context: Dict[str, Any]) -> Dict[str, Any]:
        """
        Step 3: Provide homeowner-friendly explanation
        """
        explanation = ""
        health_implications = ""
        urgency_level = "Low"
        
        confidence = step1['confidence']
        identified_species = step2['identified_species']
        
        # Generate main explanation
        if confidence >= 80:
            explanation = "Based on your description, there is a very high likelihood that mold is present in your home. "
        elif confidence >= 60:
            explanation = "Your description strongly suggests the presence of mold growth. "
        else:
            explanation = "There are some indicators that suggest possible mold growth. "
        
        # Add species-specific information
        if identified_species:
            top_species = identified_species[0]
            explanation += f"The most likely type appears to be {top_species['name']}, which {top_species['description'].lower()}. "
            
            # Health implications based on top species
            if 'toxic' in top_species['health_concerns'].lower() or 'severe' in top_species['health_concerns'].lower():
                health_implications = f"⚠️ {top_species['health_concerns']} This type of mold can pose serious health risks, especially for individuals with allergies, asthma, or compromised immune systems."
                urgency_level = "High"
            elif 'allergen' in top_species['health_concerns'].lower() or 'respiratory' in top_species['health_concerns'].lower():
                health_implications = f"⚠️ {top_species['health_concerns']} While not immediately dangerous for most people, it can cause respiratory issues and allergic reactions."
                urgency_level = "Medium"
            else:
                health_implications = f"ℹ️ {top_species['health_concerns']}"
                urgency_level = "Low"
        
        # Adjust urgency based on context
        if context.get('health_concerns'):
            urgency_level = "High"
            if health_implications:
                health_implications += " Since you've noticed health symptoms, immediate action is recommended."
            else:
                health_implications = "Since you've noticed health symptoms that coincide with the mold growth, it's important to address this situation promptly."
        
        if context.get('moisture_level') in ['Very Wet', 'Standing Water']:
            urgency_level = max(urgency_level, "High") if urgency_level != "High" else "High"
        
        # Add growth context
        time_noticed = context.get('time_noticed', '')
        if time_noticed in ['Several Months Ago', 'Over a Year Ago']:
            explanation += "Since this has been present for an extended period, the growth may be well-established and require more extensive remediation. "
        elif time_noticed in ['Today', 'This Week']:
            explanation += "Since this appears to be recent growth, addressing it quickly may prevent it from spreading further. "
        
        return {
            'explanation': explanation,
            'health_implications': health_implications,
            'urgency_level': urgency_level
        }
    
    def _step4_recommendations(self, step1: Dict, step2: Dict, step3: Dict, context: Dict[str, Any]) -> Dict[str, Any]:
        """
        Step 4: Provide actionable recommendations
        """
        recommendations = {
            'immediate': [],
            'short_term': [],
            'long_term': []
        }
        professional_testing_recommended = False
        testing_rationale = ""
        risk_level = "Low"
        
        confidence = step1['confidence']
        urgency = step3['urgency_level']
        identified_species = step2['identified_species']
        
        # Determine risk level
        if urgency == "High" or confidence >= 80:
            risk_level = "High"
        elif urgency == "Medium" or confidence >= 60:
            risk_level = "Medium"
        else:
            risk_level = "Low"
        
        # Immediate actions based on risk level
        if risk_level == "High":
            recommendations['immediate'].extend([
                "Avoid disturbing the affected area to prevent spore dispersal",
                "Ensure good ventilation in the area if safely possible",
                "Remove any porous materials (fabric, paper) from the immediate vicinity",
                "If health symptoms are present, consider temporarily relocating from the affected area"
            ])
            
            if context.get('health_concerns'):
                recommendations['immediate'].append("Consult a healthcare provider about your symptoms")
            
            professional_testing_recommended = True
            testing_rationale = "Given the high likelihood of mold presence and potential health risks, professional testing is strongly recommended to confirm the species and determine the extent of contamination."
        
        elif risk_level == "Medium":
            recommendations['immediate'].extend([
                "Increase ventilation in the affected area",
                "Address any moisture sources immediately",
                "Monitor the area closely for changes or spread"
            ])
            
            professional_testing_recommended = True
            testing_rationale = "Professional testing is recommended to confirm the presence and type of mold, which will help determine the appropriate remediation approach."
        
        else:
            recommendations['immediate'].extend([
                "Take photos to document the current state",
                "Identify and address any moisture sources",
                "Increase air circulation in the area"
            ])
        
        # Short-term recommendations
        if risk_level in ["High", "Medium"]:
            recommendations['short_term'].extend([
                "Contact a certified mold inspector for professional assessment",
                "If confirmed, hire a professional mold remediation company",
                "Do not attempt to clean large areas (>10 sq ft) yourself"
            ])
        else:
            recommendations['short_term'].extend([
                "Small areas (<3 sq ft) may be cleaned with diluted bleach solution (1:10 ratio)",
                "Wear protective equipment: N95 mask, gloves, and eye protection",
                "If growth returns after cleaning, seek professional help"
            ])
        
        # Long-term prevention (always applicable)
        recommendations['long_term'].extend([
            "Fix any water leaks or moisture problems permanently",
            "Improve ventilation in moisture-prone areas",
            "Maintain indoor humidity below 50%",
            "Regularly inspect areas prone to moisture accumulation",
            "Clean and dry any wet materials within 24-48 hours"
        ])
        
        # Location-specific recommendations
        location = context.get('location_type', '').lower()
        if location == 'bathroom':
            recommendations['long_term'].extend([
                "Use exhaust fans during and after showers",
                "Fix any grout or caulk issues",
                "Consider a dehumidifier if ventilation is poor"
            ])
        elif location == 'basement':
            recommendations['long_term'].extend([
                "Install a dehumidifier to maintain proper humidity levels",
                "Ensure proper drainage around the foundation",
                "Check for and seal any foundation cracks"
            ])
        
        # Species-specific recommendations
        if identified_species:
            top_species = identified_species[0]
            if 'stachybotrys' in top_species['scientific_name'].lower():
                recommendations['immediate'].insert(0, "DO NOT DISTURB - This may be toxic black mold")
                professional_testing_recommended = True
                testing_rationale = "Suspected Stachybotrys (toxic black mold) requires immediate professional assessment and should never be handled by untrained individuals."
                risk_level = "High"
        
        return {
            'recommendations': recommendations,
            'professional_testing_recommended': professional_testing_recommended,
            'testing_rationale': testing_rationale,
            'risk_level': risk_level
        }
