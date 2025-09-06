import pandas as pd
from typing import Dict, List, Any

class EnhancedMoldDatabaseV2:
    def __init__(self):
        # Load the comprehensive species-level database from the new CSV
        self.mold_data = {
            'Aspergillus': {
                'species': [
                    {
                        'name': 'fumigatus',
                        'description': 'Thermotolerant mold; major cause of aspergillosis; grows up to 50 °C.',
                        'indoor_growth': 'Common in damp building materials, compost, and HVAC systems.',
                        'indoor_growth_specifics': 'Common in damp building materials, compost, and HVAC systems.',
                        'allergenic_potential': 'High (esp. A. fumigatus); ABPA risk in asthmatics',
                        'toxins': 'Gliotoxin, fumitremorgins, and other metabolites',
                        'health_effects': 'Primary cause of allergic bronchopulmonary aspergillosis (ABPA); invasive aspergillosis in immunocompromised',
                        'notes': 'Thermotolerant; most medically significant Aspergillus species indoors.'
                    },
                    {
                        'name': 'niger',
                        'description': 'Black-spored Aspergillus; common indoor contaminant and food spoilage agent.',
                        'indoor_growth': 'Occurs on damp walls, spoiled food, and building materials.',
                        'indoor_growth_specifics': 'Occurs on damp walls, spoiled food, and building materials.',
                        'allergenic_potential': 'High; ABPA risk in asthmatics',
                        'toxins': 'Ochratoxin A (some strains), fumonisin B2',
                        'health_effects': 'Allergic rhinitis/asthma; ABPA; invasive disease in immunocompromised',
                        'notes': 'Black colonies; common indoor contaminant.'
                    },
                    {
                        'name': 'flavus',
                        'description': 'Yellow-green colonies; well-known aflatoxin producer.',
                        'indoor_growth': 'Can grow on damp walls, insulation, and stored grains/foods.',
                        'indoor_growth_specifics': 'Can grow on damp walls, insulation, and stored grains/foods.',
                        'allergenic_potential': 'High; ABPA risk',
                        'toxins': 'Aflatoxins B1, B2, G1, G2 (major concern)',
                        'health_effects': 'Allergic symptoms; aflatoxin exposure concerns',
                        'notes': 'Major aflatoxin producer; significant health concern.'
                    }
                ],
                'visual_characteristics': {
                    'colors': ['black', 'green', 'yellow', 'brown'],
                    'texture': 'powdery to granular',
                    'growth_pattern': 'circular colonies with radiating chains',
                    'size': 'small to medium colonies'
                },
                'overall_risk_level': 'High'
            },
            'Penicillium': {
                'species': [
                    {
                        'name': 'chrysogenum',
                        'description': 'Blue-green colonies; historical source of penicillin.',
                        'indoor_growth': 'Very common in water-damaged drywall, carpets, wallpaper, and insulation.',
                        'indoor_growth_specifics': 'Very common in water-damaged drywall, carpets, wallpaper, and insulation.',
                        'allergenic_potential': 'Moderate–High (sensitizer)',
                        'toxins': 'Produces roquefortine C, PR-toxin, and other metabolites.',
                        'health_effects': 'Common allergen; respiratory symptoms in sensitized individuals.',
                        'notes': 'Most common indoor Penicillium; blue-green colonies.'
                    },
                    {
                        'name': 'expansum',
                        'description': 'Common fruit rot agent (blue mold); blue‑green colonies.',
                        'indoor_growth': 'Occurs on spoiled fruits and occasionally damp building materials.',
                        'indoor_growth_specifics': 'Occurs on spoiled fruits and occasionally damp building materials.',
                        'allergenic_potential': 'Moderate–High (sensitizer)',
                        'toxins': 'Produces patulin and other metabolites; chiefly a food context concern.',
                        'health_effects': 'Allergic symptoms; rare infections; food spoilage toxins',
                        'notes': 'Blue mold of fruits; patulin producer.'
                    }
                ],
                'visual_characteristics': {
                    'colors': ['blue-green', 'green', 'white', 'gray'],
                    'texture': 'velvety to powdery',
                    'growth_pattern': 'brush-like conidiophores, circular colonies',
                    'size': 'small to medium colonies'
                },
                'overall_risk_level': 'Medium'
            },
            'Cladosporium': {
                'species': [
                    {
                        'name': 'cladosporioides',
                        'description': 'Olive-green colonies; most common Cladosporium species indoors.',
                        'indoor_growth': 'Frequent on damp window sills, painted surfaces, textiles, and HVAC ducts.',
                        'indoor_growth_specifics': 'Frequent on damp window sills, painted surfaces, textiles, and HVAC ducts.',
                        'allergenic_potential': 'High (major aeroallergen)',
                        'toxins': 'Generally considered allergenic rather than toxigenic; produces various metabolites.',
                        'health_effects': 'Major aeroallergen; allergic rhinitis, asthma exacerbation.',
                        'notes': 'Top 3 indoor airborne fungi; olive-green colonies.'
                    },
                    {
                        'name': 'herbarum',
                        'description': 'Widespread dematiaceous mold; major aeroallergen worldwide.',
                        'indoor_growth': 'Common on window frames, painted/damp walls, textiles, and HVAC surfaces.',
                        'indoor_growth_specifics': 'Common on window frames, painted/damp walls, textiles, and HVAC surfaces.',
                        'allergenic_potential': 'High (major aeroallergen)',
                        'toxins': 'Primarily allergenic rather than toxigenic; produces various metabolites.',
                        'health_effects': 'Allergic rhinitis/asthma; hypersensitivity in sensitized individuals',
                        'notes': 'Major outdoor and indoor aeroallergen.'
                    }
                ],
                'visual_characteristics': {
                    'colors': ['dark green', 'olive', 'brown', 'black'],
                    'texture': 'velvety to powdery',
                    'growth_pattern': 'branched chains of spores',
                    'size': 'variable colony size'
                },
                'overall_risk_level': 'Medium'
            },
            'Stachybotrys': {
                'species': [
                    {
                        'name': 'chartarum',
                        'description': 'Black mold; slow-growing on cellulose-rich, water-damaged materials.',
                        'indoor_growth': 'Grows on drywall, paper, insulation when chronically damp.',
                        'indoor_growth_specifics': 'Grows on drywall, paper, insulation when chronically damp.',
                        'allergenic_potential': 'Variable; concerns in damp buildings',
                        'toxins': 'Produces macrocyclic trichothecenes (satratoxins G, H) and other metabolites.',
                        'health_effects': 'Irritant/allergic symptoms; research on neurotoxic effects ongoing',
                        'notes': 'Black mold; requires chronic moisture; trichothecene producer.'
                    }
                ],
                'visual_characteristics': {
                    'colors': ['black', 'dark green'],
                    'texture': 'slimy when wet, powdery when dry',
                    'growth_pattern': 'dark colonies on cellulose materials',
                    'size': 'often extensive dark patches'
                },
                'overall_risk_level': 'High'
            },
            'Wallemia': {
                'species': [
                    {
                        'name': 'sebi',
                        'description': 'Xerophilic, salt/sugar-tolerant mold; very small colonies.',
                        'indoor_growth': 'Prefers dry, dusty niches and low water activity materials.',
                        'indoor_growth_specifics': 'Prefers dry, dusty niches and low water activity materials.',
                        'allergenic_potential': 'Moderate (sensitizer)',
                        'toxins': 'Reported metabolites include walleminol and walleminone (research context).',
                        'health_effects': 'Allergen reports in occupational settings; keep dust under control.',
                        'notes': 'Xerophilic; tiny colonies; found in dust and dry areas.'
                    }
                ],
                'visual_characteristics': {
                    'colors': ['brown', 'orange'],
                    'texture': 'dry, powdery',
                    'growth_pattern': 'xerophilic, tiny colonies',
                    'size': 'very small colonies'
                },
                'overall_risk_level': 'Medium'
            },
            'Alternaria': {
                'species': [
                    {
                        'name': 'alternata',
                        'description': 'Dark-pigmented mold with large spores; major allergen outdoors and indoors.',
                        'indoor_growth': 'Can colonize damp walls, window frames, and carpets; often infiltrates from outdoors.',
                        'indoor_growth_specifics': 'Can colonize damp walls, window frames, and carpets; often infiltrates from outdoors.',
                        'allergenic_potential': 'High (potent allergen)',
                        'toxins': 'Produces alternariol, alternariol monomethyl ether, tenuazonic acid, and related metabolites.',
                        'health_effects': 'Major aeroallergen; asthma exacerbation; possible toxin exposure.',
                        'notes': 'Large spores; distinctive morphology; major allergen.'
                    }
                ],
                'visual_characteristics': {
                    'colors': ['dark brown', 'black', 'olive'],
                    'texture': 'woolly to velvety',
                    'growth_pattern': 'branched hyphae with large spores',
                    'size': 'large distinctive spores'
                },
                'overall_risk_level': 'High'
            }
        }
    
    def get_species_details(self, genus: str, species: str = None) -> Dict[str, Any]:
        """Get detailed information about a specific genus or species"""
        if genus not in self.mold_data:
            return {}
        
        genus_data = self.mold_data[genus]
        
        if species:
            # Find specific species
            for species_data in genus_data['species']:
                if species_data['name'] == species:
                    return {
                        'genus': genus,
                        'species': species,
                        'full_name': f"{genus} {species}",
                        **species_data,
                        'visual_characteristics': genus_data['visual_characteristics'],
                        'overall_risk_level': genus_data['overall_risk_level']
                    }
        
        # Return genus info with all species
        return {
            'genus': genus,
            'species_list': genus_data['species'],
            'visual_characteristics': genus_data['visual_characteristics'],
            'overall_risk_level': genus_data['overall_risk_level']
        }
    
    def identify_species_by_characteristics(self, colors: List[str], texture: str, growth_pattern: str) -> List[Dict[str, Any]]:
        """Enhanced species identification with detailed information"""
        matches = []
        
        for genus, data in self.mold_data.items():
            # Check visual characteristics match
            visual_chars = data['visual_characteristics']
            score = 0
            reasoning = []
            
            # Color matching
            color_matches = [color for color in colors if any(color.lower() in vc.lower() for vc in visual_chars['colors'])]
            if color_matches:
                score += len(color_matches) * 2
                reasoning.append(f"Color match: {', '.join(color_matches)}")
            
            # Texture matching
            if texture and any(word in visual_chars['texture'].lower() for word in texture.lower().split()):
                score += 3
                reasoning.append(f"Texture match: {texture}")
            
            # Growth pattern matching
            if growth_pattern and any(word in visual_chars['growth_pattern'].lower() for word in growth_pattern.lower().split()):
                score += 2
                reasoning.append("Growth pattern match")
            
            if score > 0:
                confidence = min(95, score * 15)
                
                # Get the most common species for this genus
                primary_species = data['species'][0] if data['species'] else {'name': 'unknown'}
                
                matches.append({
                    'genus': genus,
                    'species': primary_species['name'],
                    'species_name': f"{genus} {primary_species['name']}",
                    'full_name': f"{genus} {primary_species['name']}",
                    'confidence': confidence,
                    'score': score,
                    'reasoning': '; '.join(reasoning),
                    'risk_level': data['overall_risk_level'],
                    'species_details': primary_species,
                    'visual_characteristics': data['visual_characteristics']
                })
        
        # Sort by score and return top matches
        matches.sort(key=lambda x: x['score'], reverse=True)
        return matches[:5]
    
    def get_species_info(self, genus: str) -> Dict[str, Any]:
        """Get basic species info for compatibility"""
        if genus not in self.mold_data:
            return {}
        return {
            'risk_level': self.mold_data[genus]['overall_risk_level'],
            'health_effects': 'Multiple species with varying effects'
        }
    
    def get_detailed_species_info(self, genus: str, species: str = None) -> Dict[str, Any]:
        """Get comprehensive species information for display"""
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
        
        # Format for comprehensive display using your spreadsheet data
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
                    if 'allergen' in species_info.get('allergenic_potential', '').lower():
                        risk_assessment['allergenic_concerns'].append(f"{genus}: {species_info.get('allergenic_potential', '')}")
                    
                    toxins = species_info.get('toxins', '')
                    if toxins and 'not' not in toxins.lower():
                        risk_assessment['toxic_concerns'].append(f"{genus}: {toxins}")
        
        # Determine overall risk
        if high_risk_count > 0:
            risk_assessment['overall_risk'] = 'High'
        elif medium_risk_count > 0:
            risk_assessment['overall_risk'] = 'Medium'
        
        return risk_assessment