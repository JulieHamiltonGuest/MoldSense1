from typing import Dict, Any

class MoldDatabase:
    def __init__(self):
        self.species_data = {
            'Stachybotrys chartarum': {
                'common_name': 'Black Mold (Toxic Black Mold)',
                'description': 'A notorious toxic mold that produces mycotoxins and thrives in water-damaged buildings',
                'health_concerns': 'Can produce toxic compounds (mycotoxins) that may cause severe respiratory problems, neurological issues, and other serious health effects',
                'characteristics': {
                    'colors': ['black', 'dark green'],
                    'textures': ['slimy', 'wet', 'gelatinous'],
                    'preferred_locations': ['bathroom', 'basement', 'areas with water damage'],
                    'moisture_preference': 'high',
                    'growth_rate': 'moderate',
                    'substrate_preference': ['cellulose', 'paper', 'wood', 'drywall']
                }
            },
            'Aspergillus niger': {
                'common_name': 'Black Aspergillus',
                'description': 'A common black mold that appears powdery and can grow on various surfaces',
                'health_concerns': 'Generally less toxic than Stachybotrys but can cause respiratory issues and allergic reactions, especially in sensitive individuals',
                'characteristics': {
                    'colors': ['black', 'dark brown'],
                    'textures': ['powdery', 'dusty', 'granular'],
                    'preferred_locations': ['kitchen', 'bathroom', 'areas with poor ventilation'],
                    'moisture_preference': 'moderate',
                    'growth_rate': 'fast',
                    'substrate_preference': ['food', 'organic matter', 'dust']
                }
            },
            'Aspergillus fumigatus': {
                'common_name': 'Blue-Green Aspergillus',
                'description': 'A common mold with blue-green coloration that can become airborne easily',
                'health_concerns': 'Can cause aspergillosis, particularly dangerous for immunocompromised individuals and those with lung conditions',
                'characteristics': {
                    'colors': ['blue', 'green', 'gray'],
                    'textures': ['powdery', 'velvety'],
                    'preferred_locations': ['air conditioning systems', 'compost', 'soil'],
                    'moisture_preference': 'moderate',
                    'growth_rate': 'fast',
                    'substrate_preference': ['organic debris', 'compost', 'soil']
                }
            },
            'Penicillium chrysogenum': {
                'common_name': 'Blue-Green Penicillium',
                'description': 'The source of penicillin antibiotic, but still problematic as indoor mold',
                'health_concerns': 'Can cause allergic reactions and respiratory problems; generally less severe than other species',
                'characteristics': {
                    'colors': ['blue', 'green', 'white'],
                    'textures': ['powdery', 'velvety'],
                    'preferred_locations': ['food storage areas', 'refrigerators', 'damp areas'],
                    'moisture_preference': 'moderate',
                    'growth_rate': 'fast',
                    'substrate_preference': ['food', 'paper', 'textiles']
                }
            },
            'Cladosporium herbarum': {
                'common_name': 'Black/Brown Cladosporium',
                'description': 'One of the most common indoor molds with a characteristic olive-green to brown color',
                'health_concerns': 'Common allergen that can trigger asthma and hay fever symptoms',
                'characteristics': {
                    'colors': ['olive', 'brown', 'black'],
                    'textures': ['velvety', 'powdery'],
                    'preferred_locations': ['fabrics', 'carpets', 'wood surfaces'],
                    'moisture_preference': 'low',
                    'growth_rate': 'moderate',
                    'substrate_preference': ['textiles', 'wood', 'paint']
                }
            },
            'Alternaria alternata': {
                'common_name': 'Alternaria',
                'description': 'A common outdoor mold that can grow indoors, forming dark velvety patches',
                'health_concerns': 'Strong allergen that can cause severe asthma attacks and allergic reactions',
                'characteristics': {
                    'colors': ['dark brown', 'black'],
                    'textures': ['velvety', 'woolly'],
                    'preferred_locations': ['showers', 'around leaky pipes', 'damp areas'],
                    'moisture_preference': 'moderate',
                    'growth_rate': 'moderate',
                    'substrate_preference': ['textiles', 'carpet', 'wood']
                }
            },
            'Chaetomium globosum': {
                'common_name': 'Chaetomium',
                'description': 'A cellulose-loving mold that often indicates ongoing moisture problems',
                'health_concerns': 'Can produce mycotoxins and cause allergic reactions; associated with chronic moisture problems',
                'characteristics': {
                    'colors': ['white', 'gray', 'brown'],
                    'textures': ['cottony', 'woolly'],
                    'preferred_locations': ['drywall', 'paper', 'cardboard'],
                    'moisture_preference': 'high',
                    'growth_rate': 'moderate',
                    'substrate_preference': ['cellulose', 'paper', 'drywall']
                }
            },
            'Fusarium solani': {
                'common_name': 'Fusarium',
                'description': 'A colorful mold that can appear pink, red, or white and loves wet conditions',
                'health_concerns': 'Can cause skin and nail infections, eye infections, and respiratory problems',
                'characteristics': {
                    'colors': ['pink', 'red', 'white'],
                    'textures': ['cottony', 'woolly'],
                    'preferred_locations': ['humidifiers', 'around water damage'],
                    'moisture_preference': 'high',
                    'growth_rate': 'fast',
                    'substrate_preference': ['water-damaged materials', 'humidifiers']
                }
            },
            'Aureobasidium pullulans': {
                'common_name': 'Aureobasidium',
                'description': 'A pink or black yeast-like mold that appears slimy when wet',
                'health_concerns': 'Generally considered less harmful but can cause skin and eye irritation',
                'characteristics': {
                    'colors': ['pink', 'black', 'brown'],
                    'textures': ['slimy', 'yeast-like'],
                    'preferred_locations': ['bathroom surfaces', 'window sills'],
                    'moisture_preference': 'high',
                    'growth_rate': 'moderate',
                    'substrate_preference': ['painted surfaces', 'caulk', 'wood']
                }
            },
            'Trichoderma viride': {
                'common_name': 'Trichoderma',
                'description': 'A fast-growing green and white mold that can quickly overtake other molds',
                'health_concerns': 'Can produce mycotoxins and cause respiratory and liver problems',
                'characteristics': {
                    'colors': ['green', 'white'],
                    'textures': ['woolly', 'dense'],
                    'preferred_locations': ['wet carpet', 'paper', 'textiles'],
                    'moisture_preference': 'high',
                    'growth_rate': 'very fast',
                    'substrate_preference': ['paper', 'textiles', 'wood']
                }
            }
        }
    
    def get_all_species(self) -> Dict[str, Any]:
        """Return all species data"""
        return self.species_data
    
    def get_species_by_name(self, scientific_name: str) -> Dict[str, Any]:
        """Get specific species data by scientific name"""
        return self.species_data.get(scientific_name, {})
    
    def search_by_characteristics(self, color: str = None, texture: str = None, location: str = None) -> Dict[str, Any]:
        """Search for species matching specific characteristics"""
        matching_species = {}
        
        for species_name, species_data in self.species_data.items():
            match = True
            characteristics = species_data['characteristics']
            
            if color and color.lower() not in [c.lower() for c in characteristics['colors']]:
                match = False
            
            if texture and texture.lower() not in [t.lower() for t in characteristics['textures']]:
                match = False
            
            if location and location.lower() not in [l.lower() for l in characteristics['preferred_locations']]:
                match = False
            
            if match:
                matching_species[species_name] = species_data
        
        return matching_species
    
    def get_high_risk_species(self) -> Dict[str, Any]:
        """Return species that are considered high risk"""
        high_risk = {}
        high_risk_indicators = ['toxic', 'severe', 'mycotoxin', 'dangerous']
        
        for species_name, species_data in self.species_data.items():
            health_concerns = species_data['health_concerns'].lower()
            if any(indicator in health_concerns for indicator in high_risk_indicators):
                high_risk[species_name] = species_data
        
        return high_risk
