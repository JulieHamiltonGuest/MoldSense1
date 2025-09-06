import pandas as pd
from typing import Dict, List, Any

class EnhancedMoldDatabaseV3:
    def __init__(self):
        """Load the cleaned comprehensive species database"""
        try:
            # Load the cleaned CSV data
            df = pd.read_csv('cleaned_mold_data.csv')
            self.mold_data = {}
            
            # Process each genus
            for genus in df['genus'].unique():
                genus_data = df[df['genus'] == genus]
                
                species_list = []
                for _, row in genus_data.iterrows():
                    species_list.append({
                        'name': row['species'],
                        'description': row.get('species_description', 'No description available'),
                        'indoor_growth': row['Potential Areas of Growth in Your Home'],
                        'indoor_growth_specifics': row.get('indoor_growth_specifics', row['Potential Areas of Growth in Your Home']),
                        'allergenic_potential': row['Health Information_Allergenic Potential'], 
                        'toxins': row['Health Information_ Known/Suspected Toxins'],
                        'health_effects': row['Health Effects Summary'],
                        'notes': row.get('Additional Notes', 'No additional notes available'),
                        'health_effects_specifics': row.get('health_effects_specifics', row['Health Effects Summary']),
                        'toxins_specifics': row.get('toxins_specifics', row['Health Information_ Known/Suspected Toxins'])
                    })
                
                # Determine overall risk level based on species data
                risk_levels = []
                for species in species_list:
                    allergenic = species.get('allergenic_potential', '').lower()
                    if 'high' in allergenic:
                        risk_levels.append('High')
                    elif 'moderate' in allergenic:
                        risk_levels.append('Medium')
                    else:
                        risk_levels.append('Low')
                
                # Overall genus risk is the highest individual species risk
                if 'High' in risk_levels:
                    overall_risk = 'High'
                elif 'Medium' in risk_levels:
                    overall_risk = 'Medium'
                else:
                    overall_risk = 'Low'
                
                self.mold_data[genus] = {
                    'species': species_list,
                    'overall_risk_level': overall_risk,
                    'visual_characteristics': {
                        'colors': ['various'],
                        'texture': 'varies by species',
                        'growth_pattern': 'species dependent',
                        'size': 'variable'
                    }
                }
                
            print(f"Successfully loaded {len(self.mold_data)} genera with detailed species information")
            
        except Exception as e:
            print(f"Error loading cleaned data: {e}")
            # Fallback to minimal data
            self.mold_data = {}
    
    def get_species_details(self, genus: str, species: str = None) -> Dict[str, Any]:
        """Get species details from the database"""
        if genus not in self.mold_data:
            return {}
        
        genus_data = self.mold_data[genus]
        
        if species:
            # Find specific species
            for sp in genus_data['species']:
                if sp['name'].lower() == species.lower():
                    return sp
            
            # Try partial match
            for sp in genus_data['species']:
                if species.lower() in sp['name'].lower() or sp['name'].lower() in species.lower():
                    return sp
        
        # Return first species if no specific match
        if genus_data['species']:
            return genus_data['species'][0]
        
        return {}
    
    def get_detailed_species_info(self, genus: str, species: str = None) -> Dict[str, Any]:
        """Get comprehensive species information for display using cleaned data"""
        if genus not in self.mold_data:
            return {}
            
        genus_data = self.mold_data[genus]
        
        # Find the specific species or use the first one
        species_info = None
        if species:
            # Try exact match first
            for sp in genus_data['species']:
                if sp['name'].lower() == species.lower():
                    species_info = sp
                    break
            
            # Try partial match if exact fails
            if not species_info:
                for sp in genus_data['species']:
                    if species.lower() in sp['name'].lower() or sp['name'].lower() in species.lower():
                        species_info = sp
                        break
        
        if not species_info and genus_data['species']:
            species_info = genus_data['species'][0]  # Use first species as default
            
        if not species_info:
            return {}
        
        # Format for comprehensive display using your exact spreadsheet columns
        return {
            'identification': {
                'genus': genus,
                'species': species_info['name'],
                'full_scientific_name': f"{genus} {species_info['name']}",
                'species_description': species_info.get('description', 'No description available')
            },
            'growth_locations': {
                'indoor_growth': species_info.get('indoor_growth', 'Unknown growth patterns'),
                'indoor_growth_specifics': species_info.get('indoor_growth_specifics', 'No specific location data available')
            },
            'health_information': {
                'allergenic_potential': species_info.get('allergenic_potential', 'Unknown allergenic potential'),
                'known_suspected_toxins': species_info.get('toxins', 'No toxin information available'),
                'health_effects_summary': species_info.get('health_effects', 'No health effect information available'),
                'overall_risk_level': genus_data.get('overall_risk_level', 'Unknown')
            },
            'additional_notes': species_info.get('notes', 'No additional notes available'),
            'visual_characteristics': genus_data.get('visual_characteristics', {})
        }
    
    def get_species_info(self, genus: str) -> Dict[str, Any]:
        """Get basic species info for compatibility"""
        if genus not in self.mold_data:
            return {}
        return {
            'risk_level': self.mold_data[genus]['overall_risk_level'],
            'health_effects': f"Multiple species with varying effects. See detailed information for specifics."
        }
    
    def identify_from_characteristics(self, characteristics: Dict[str, Any]) -> List[Dict[str, Any]]:
        """Identify species from visual characteristics"""
        matches = []
        
        # Simple matching based on available data
        for genus, data in self.mold_data.items():
            confidence = 50  # Base confidence
            score = 0
            reasoning = []
            
            # Basic matching logic - can be enhanced
            if genus in ['Aspergillus', 'Penicillium', 'Cladosporium', 'Stachybotrys']:
                confidence += 10
                score += 10
                reasoning.append(f"Common indoor genus: {genus}")
            
            if matches or len(matches) < 5:  # Limit results
                # Get the most common species for this genus
                primary_species = data['species'][0] if data['species'] else {'name': 'unknown'}
                
                matches.append({
                    'genus': genus,
                    'species': primary_species['name'],
                    'species_name': f"{genus} {primary_species['name']}",
                    'full_name': f"{genus} {primary_species['name']}",
                    'confidence': confidence,
                    'score': score,
                    'reasoning': '; '.join(reasoning) if reasoning else 'Generic identification',
                    'risk_level': data['overall_risk_level'],
                    'species_details': primary_species,
                    'visual_characteristics': data['visual_characteristics']
                })
        
        # Sort by score and return top matches
        matches.sort(key=lambda x: x['score'], reverse=True)
        return matches[:5]
    
    def analyze_health_risk(self, identified_species: List[str]) -> Dict[str, Any]:
        """Analyze health risk based on identified species"""
        risk_assessment = {
            'overall_risk': 'Low',
            'allergenic_concerns': [],
            'toxic_concerns': [],
            'specific_recommendations': []
        }
        
        high_risk_count = 0
        medium_risk_count = 0
        
        for genus in identified_species:
            if genus in self.mold_data:
                data = self.mold_data[genus]
                
                if data['overall_risk_level'] == 'High':
                    high_risk_count += 1
                elif data['overall_risk_level'] == 'Medium':
                    medium_risk_count += 1
                
                # Add specific concerns from species data
                for species_info in data['species']:
                    allergenic = species_info.get('allergenic_potential', '')
                    if 'high' in allergenic.lower() or 'allergen' in allergenic.lower():
                        risk_assessment['allergenic_concerns'].append(f"{genus}: {allergenic}")
                    
                    toxins = species_info.get('toxins', '')
                    if toxins and 'not' not in toxins.lower() and len(toxins) > 10:
                        risk_assessment['toxic_concerns'].append(f"{genus}: {toxins}")
        
        # Determine overall risk
        if high_risk_count > 0:
            risk_assessment['overall_risk'] = 'High'
        elif medium_risk_count > 0:
            risk_assessment['overall_risk'] = 'Medium'
        
        return risk_assessment