import pandas as pd
from typing import Dict, List, Any

class EnhancedMoldDatabase:
    def __init__(self):
        # Load the comprehensive mold database from the CSV
        self.mold_data = {
            'Aspergillus': {
                'species': ['fumigatus', 'niger', 'flavus', 'versicolor', 'ochraceus'],
                'indoor_growth': 'Common on dust, HVAC, damp building materials',
                'allergenic_potential': 'High (esp. A. fumigatus); ABPA risk in asthmatics',
                'toxins': 'Aflatoxins (A. flavus); Ochratoxin A (A. ochraceus); Sterigmatocystin (A. versicolor)',
                'health_effects': 'Allergic rhinitis/asthma; ABPA; invasive disease in immunocompromised',
                'visual_characteristics': {
                    'colors': ['black', 'green', 'yellow', 'brown'],
                    'texture': 'powdery to granular',
                    'growth_pattern': 'circular colonies with radiating chains',
                    'size': 'small to medium colonies'
                },
                'risk_level': 'High'
            },
            'Penicillium': {
                'species': ['chrysogenum', 'expansum', 'verrucosum', 'citrinum'],
                'indoor_growth': 'Very common on damp drywall, food, dust',
                'allergenic_potential': 'Moderate–High (sensitizer)',
                'toxins': 'Ochratoxin A (P. verrucosum); Patulin (P. expansum); Citrinin (P. citrinum)',
                'health_effects': 'Allergic symptoms; rare infections; food spoilage toxins',
                'visual_characteristics': {
                    'colors': ['blue-green', 'green', 'white', 'gray'],
                    'texture': 'velvety to powdery',
                    'growth_pattern': 'brush-like conidiophores, circular colonies',
                    'size': 'small to medium colonies'
                },
                'risk_level': 'Medium'
            },
            'Cladosporium': {
                'species': ['cladosporioides', 'herbarum'],
                'indoor_growth': 'Common on painted surfaces, window sills, textiles',
                'allergenic_potential': 'High (major aeroallergen)',
                'toxins': 'Generally low toxigenic; allergens prominent',
                'health_effects': 'Allergic rhinitis/asthma; hypersensitivity in sensitized individuals',
                'visual_characteristics': {
                    'colors': ['dark green', 'brown', 'black'],
                    'texture': 'velvety to powdery',
                    'growth_pattern': 'branched chains of spores',
                    'size': 'variable colony size'
                },
                'risk_level': 'Medium'
            },
            'Alternaria': {
                'species': ['alternata', 'tenuissima'],
                'indoor_growth': 'Often infiltrates indoors from outdoors; can grow on damp materials',
                'allergenic_potential': 'High (potent allergen)',
                'toxins': 'Alternariol (AOH), AME, TeA, TEN',
                'health_effects': 'Allergic rhinitis/asthma; possible toxin exposure via food',
                'visual_characteristics': {
                    'colors': ['dark brown', 'black', 'olive'],
                    'texture': 'woolly to velvety',
                    'growth_pattern': 'branched hyphae with large spores',
                    'size': 'large distinctive spores'
                },
                'risk_level': 'High'
            },
            'Stachybotrys': {
                'species': ['chartarum'],
                'indoor_growth': 'Water-damaged cellulose (drywall, paper)',
                'allergenic_potential': 'Variable; concerns in damp buildings',
                'toxins': 'Macrocyclic trichothecenes (satratoxins)',
                'health_effects': 'Irritant/allergic symptoms; research on neurotoxic effects ongoing',
                'visual_characteristics': {
                    'colors': ['black', 'dark green'],
                    'texture': 'slimy when wet, powdery when dry',
                    'growth_pattern': 'dark colonies on cellulose materials',
                    'size': 'often extensive dark patches'
                },
                'risk_level': 'High'
            },
            'Chaetomium': {
                'species': ['globosum'],
                'indoor_growth': 'Water-damaged gypsum/wood',
                'allergenic_potential': 'Moderate (sensitizer/irritant)',
                'toxins': 'Chaetoglobosins (A, C)',
                'health_effects': 'Irritant effects; opportunistic infections are rare',
                'visual_characteristics': {
                    'colors': ['gray', 'brown', 'black'],
                    'texture': 'cottony colonies',
                    'growth_pattern': 'perithecia visible under scope',
                    'size': 'fluffy appearance'
                },
                'risk_level': 'Medium'
            },
            'Fusarium': {
                'species': ['oxysporum', 'solani'],
                'indoor_growth': 'Can occur on very damp materials',
                'allergenic_potential': 'Moderate',
                'toxins': 'Fumonisins, trichothecenes (varies by species)',
                'health_effects': 'Irritation; opportunistic infections rare indoors',
                'visual_characteristics': {
                    'colors': ['pink', 'purple', 'white', 'yellow'],
                    'texture': 'cottony to woolly',
                    'growth_pattern': 'rapid growth with colorful colonies',
                    'size': 'fast-spreading colonies'
                },
                'risk_level': 'Medium'
            },
            'Mucor': {
                'species': ['racemosus'],
                'indoor_growth': 'Very damp substrates; soil-contaminant indoors',
                'allergenic_potential': 'Low–Moderate',
                'toxins': 'Not major indoor mycotoxin producer',
                'health_effects': 'Rhinosinusitis risk in immunocompromised (mucormycosis)',
                'visual_characteristics': {
                    'colors': ['white', 'gray', 'brown'],
                    'texture': 'fluffy, cotton-like',
                    'growth_pattern': 'fast-growing, non-septate hyphae',
                    'size': 'rapidly expanding colonies'
                },
                'risk_level': 'Low'
            },
            'Rhizopus': {
                'species': ['stolonifer'],
                'indoor_growth': 'Food spoilage; very damp areas',
                'allergenic_potential': 'Low–Moderate',
                'toxins': 'Notable for spoilage rather than indoor toxins',
                'health_effects': 'Allergy/irritant; severe infections in immunocompromised',
                'visual_characteristics': {
                    'colors': ['black', 'white', 'gray'],
                    'texture': 'fluffy with black sporangia',
                    'growth_pattern': 'stolons connecting sporangia',
                    'size': 'distinctive black bread mold appearance'
                },
                'risk_level': 'Low'
            },
            'Trichoderma': {
                'species': ['harzianum'],
                'indoor_growth': 'Damp drywall, wood',
                'allergenic_potential': 'Moderate',
                'toxins': 'Peptaibols; other metabolites',
                'health_effects': 'Allergic/irritant; rare infections',
                'visual_characteristics': {
                    'colors': ['green', 'white'],
                    'texture': 'fluffy to compact',
                    'growth_pattern': 'concentric rings, green spore masses',
                    'size': 'distinctive green coloration'
                },
                'risk_level': 'Medium'
            },
            'Ulocladium': {
                'species': ['chartarum'],
                'indoor_growth': 'Water-damaged materials',
                'allergenic_potential': 'Moderate (similar to Alternaria)',
                'toxins': 'Alternaria-like metabolites (reported)',
                'health_effects': 'Allergic/irritant',
                'visual_characteristics': {
                    'colors': ['dark brown', 'black'],
                    'texture': 'velvety colonies',
                    'growth_pattern': 'large muriform spores',
                    'size': 'dark, velvety appearance'
                },
                'risk_level': 'Medium'
            },
            'Curvularia': {
                'species': ['lunata'],
                'indoor_growth': 'HVAC, dust, damp areas',
                'allergenic_potential': 'Moderate–High (sensitizer)',
                'toxins': 'Curvularins (some species)',
                'health_effects': 'Allergic rhinitis/asthma; rare infections',
                'visual_characteristics': {
                    'colors': ['brown', 'black', 'olive'],
                    'texture': 'woolly to velvety',
                    'growth_pattern': 'bent/curved conidia',
                    'size': 'distinctive curved spores'
                },
                'risk_level': 'Medium'
            },
            'Aureobasidium': {
                'species': ['pullulans'],
                'indoor_growth': 'Bathrooms, window frames, silicone seals',
                'allergenic_potential': 'Moderate (sensitizer)',
                'toxins': 'Melanin-associated; not major classical mycotoxins',
                'health_effects': 'Allergic/irritant; biofilm former',
                'visual_characteristics': {
                    'colors': ['pink', 'black', 'brown'],
                    'texture': 'slimy, yeast-like',
                    'growth_pattern': 'biofilm formation',
                    'size': 'slimy colonies in wet areas'
                },
                'risk_level': 'Low'
            },
            'Wallemia': {
                'species': ['sebi'],
                'indoor_growth': 'Dust, very dry/halophilic niches',
                'allergenic_potential': 'Moderate (sensitizer)',
                'toxins': 'Walleminol, walleminone (reported)',
                'health_effects': 'Allergy; occupational exposure reports',
                'visual_characteristics': {
                    'colors': ['brown', 'orange'],
                    'texture': 'dry, powdery',
                    'growth_pattern': 'xerophilic, tiny colonies',
                    'size': 'very small colonies'
                },
                'risk_level': 'Medium'  # Corrected from Low to Medium per CSV data
            },
            'Epicoccum': {
                'species': ['nigrum'],
                'indoor_growth': 'Dust, textiles, paper',
                'allergenic_potential': 'Moderate–High (sensitizer)',
                'toxins': 'Epicorazines (reported)',
                'health_effects': 'Allergic rhinitis/asthma',
                'visual_characteristics': {
                    'colors': ['orange', 'black', 'yellow'],
                    'texture': 'powdery to granular',
                    'growth_pattern': 'muriform spores',
                    'size': 'distinctive orange/black colonies'
                },
                'risk_level': 'Medium'
            },
            'Scopulariopsis': {
                'species': ['brevicaulis'],
                'indoor_growth': 'Damp materials, dust',
                'allergenic_potential': 'Moderate',
                'toxins': 'Scopularides (reported); not primary indoor toxin source',
                'health_effects': 'Allergic; nail infections (onychomycosis) in clinical context',
                'visual_characteristics': {
                    'colors': ['white', 'tan', 'brown'],
                    'texture': 'dry, powdery',
                    'growth_pattern': 'branched conidiophores',
                    'size': 'powdery colonies'
                },
                'risk_level': 'Low'
            }
        }
    
    def identify_species_by_characteristics(self, colors: List[str], texture: str, growth_pattern: str) -> List[Dict[str, Any]]:
        """Identify possible species based on visual characteristics"""
        matches = []
        
        for genus, data in self.mold_data.items():
            score = 0
            reasoning = []
            
            # Check color matches
            visual_chars = data['visual_characteristics']
            color_matches = [color for color in colors if any(color.lower() in vc.lower() for vc in visual_chars['colors'])]
            if color_matches:
                score += len(color_matches) * 2
                reasoning.append(f"Color match: {', '.join(color_matches)}")
            
            # Check texture matches
            if texture and any(texture.lower() in visual_chars['texture'].lower() for word in texture.split()):
                score += 3
                reasoning.append(f"Texture match: {texture}")
            
            # Check growth pattern matches
            if growth_pattern and any(word in visual_chars['growth_pattern'].lower() for word in growth_pattern.lower().split()):
                score += 2
                reasoning.append(f"Growth pattern match")
            
            if score > 0:
                confidence = min(95, score * 15)  # Scale score to percentage
                matches.append({
                    'genus': genus,
                    'species': data['species'][0] if data['species'] else 'unknown',
                    'confidence': confidence,
                    'score': score,
                    'reasoning': '; '.join(reasoning),
                    'risk_level': data['risk_level'],
                    'health_effects': data['health_effects'],
                    'indoor_growth': data['indoor_growth']
                })
        
        # Sort by score and return top matches
        matches.sort(key=lambda x: x['score'], reverse=True)
        return matches[:5]  # Return top 5 matches
    
    def get_species_info(self, genus: str) -> Dict[str, Any]:
        """Get detailed information about a specific genus"""
        return self.mold_data.get(genus, {})
    
    def get_high_risk_species(self) -> List[str]:
        """Get list of high-risk mold species"""
        high_risk = []
        for genus, data in self.mold_data.items():
            if data.get('risk_level') == 'High':
                high_risk.append(genus)
        return high_risk
    
    def get_species_by_location(self, location: str) -> List[str]:
        """Get mold species commonly found in specific locations"""
        location_matches = []
        location_lower = location.lower()
        
        for genus, data in self.mold_data.items():
            indoor_growth = data['indoor_growth'].lower()
            if any(keyword in indoor_growth for keyword in location_lower.split()):
                location_matches.append({
                    'genus': genus,
                    'growth_info': data['indoor_growth'],
                    'risk_level': data['risk_level']
                })
        
        return location_matches
    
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
        
        for species in identified_species:
            if species in self.mold_data:
                data = self.mold_data[species]
                
                if data['risk_level'] == 'High':
                    high_risk_count += 1
                elif data['risk_level'] == 'Medium':
                    medium_risk_count += 1
                
                # Add specific concerns
                if 'allergen' in data['allergenic_potential'].lower():
                    risk_assessment['allergenic_concerns'].append(f"{species}: {data['allergenic_potential']}")
                
                if data['toxins'] and 'not' not in data['toxins'].lower():
                    risk_assessment['toxic_concerns'].append(f"{species}: {data['toxins']}")
        
        # Determine overall risk
        if high_risk_count > 0:
            risk_assessment['overall_risk'] = 'High'
        elif medium_risk_count > 0:
            risk_assessment['overall_risk'] = 'Medium'
        
        return risk_assessment