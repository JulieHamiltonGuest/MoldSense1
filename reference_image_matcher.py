import os
import base64
import cv2
import numpy as np
from PIL import Image
from io import BytesIO
from typing import Dict, List, Any, Tuple
import glob

class ReferenceImageMatcher:
    def __init__(self):
        self.reference_images = {}
        self.load_reference_images()
    
    def load_reference_images(self):
        """Load and catalog reference images by species"""
        reference_path = "attached_assets"
        
        # Map filenames to species
        species_mapping = {
            'aspergillus': ['Aspergillus'],
            'stachybotrys': ['Stachybotrys'],
            'alternaria': ['Alternaria'],
            'trichoderma': ['Trichoderma'],
            'ulocladium': ['Ulocladium'],
            'wallemia': ['Wallemia'],
            'rhizopus': ['Rhizopus'],
            'epicoccum': ['Epicoccum'],
            'fusarium': ['Fusarium']
        }
        
        # Find all image files
        image_files = glob.glob(os.path.join(reference_path, "*.jpg")) + \
                     glob.glob(os.path.join(reference_path, "*.jpeg")) + \
                     glob.glob(os.path.join(reference_path, "*.png"))
        
        for image_path in image_files:
            filename = os.path.basename(image_path).lower()
            
            # Identify species from filename
            for species_key, species_names in species_mapping.items():
                if species_key in filename:
                    species = species_names[0]
                    if species not in self.reference_images:
                        self.reference_images[species] = []
                    
                    try:
                        # Load and process reference image
                        img = cv2.imread(image_path)
                        if img is not None:
                            self.reference_images[species].append({
                                'path': image_path,
                                'filename': os.path.basename(image_path),
                                'image': img,
                                'features': self.extract_visual_features(img)
                            })
                    except Exception as e:
                        print(f"Error loading {image_path}: {e}")
    
    def extract_visual_features(self, img: np.ndarray) -> Dict[str, Any]:
        """Extract visual features from an image for comparison"""
        try:
            # Convert to different color spaces
            hsv = cv2.cvtColor(img, cv2.COLOR_BGR2HSV)
            gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)
            
            features = {}
            
            # Color analysis
            features['dominant_colors'] = self.get_dominant_colors(img)
            features['color_histogram'] = cv2.calcHist([hsv], [0, 1], None, [50, 60], [0, 180, 0, 256])
            
            # Texture analysis
            features['texture_score'] = self.calculate_texture_score(gray)
            
            # Shape/pattern analysis
            features['edge_density'] = self.calculate_edge_density(gray)
            features['circular_patterns'] = self.detect_circular_patterns(gray)
            
            # Overall characteristics
            features['brightness'] = np.mean(gray)
            features['contrast'] = np.std(gray)
            
            return features
            
        except Exception as e:
            return {'error': f"Feature extraction failed: {e}"}
    
    def get_dominant_colors(self, img: np.ndarray, k: int = 3) -> List[str]:
        """Get dominant colors in the image"""
        try:
            # Reshape image to be a list of pixels
            data = img.reshape((-1, 3))
            data = np.float32(data)
            
            # Apply k-means clustering
            criteria = (cv2.TERM_CRITERIA_EPS + cv2.TERM_CRITERIA_MAX_ITER, 20, 1.0)
            _, labels, centers = cv2.kmeans(data, k, None, criteria, 10, cv2.KMEANS_RANDOM_CENTERS)
            
            # Convert to color names
            color_names = []
            for center in centers:
                b, g, r = center
                color_name = self.bgr_to_color_name(b, g, r)
                color_names.append(color_name)
            
            return color_names
            
        except Exception:
            return ['unknown']
    
    def bgr_to_color_name(self, b: float, g: float, r: float) -> str:
        """Convert BGR values to color names"""
        # Simple color classification
        if r < 50 and g < 50 and b < 50:
            return 'black'
        elif r > 200 and g > 200 and b > 200:
            return 'white'
        elif g > r and g > b:
            if g > 150:
                return 'green'
            else:
                return 'dark_green'
        elif r > g and r > b:
            if r > 150:
                return 'red'
            else:
                return 'brown'
        elif b > r and b > g:
            return 'blue'
        elif r > 100 and g > 100 and b < 100:
            return 'yellow'
        elif r > 100 and g < 100 and b > 100:
            return 'purple'
        else:
            return 'gray'
    
    def calculate_texture_score(self, gray: np.ndarray) -> float:
        """Calculate texture complexity score"""
        try:
            # Use Sobel operator for texture analysis
            sobelx = cv2.Sobel(gray, cv2.CV_64F, 1, 0, ksize=3)
            sobely = cv2.Sobel(gray, cv2.CV_64F, 0, 1, ksize=3)
            sobel_magnitude = np.sqrt(sobelx**2 + sobely**2)
            return float(np.mean(sobel_magnitude))
        except Exception:
            return 0.0
    
    def calculate_edge_density(self, gray: np.ndarray) -> float:
        """Calculate edge density"""
        try:
            edges = cv2.Canny(gray, 50, 150)
            return float(cv2.countNonZero(edges) / (edges.shape[0] * edges.shape[1]))
        except Exception:
            return 0.0
    
    def detect_circular_patterns(self, gray: np.ndarray) -> int:
        """Detect circular patterns (mold colonies)"""
        try:
            circles = cv2.HoughCircles(gray, cv2.HOUGH_GRADIENT, 1, 20,
                                     param1=50, param2=30, minRadius=10, maxRadius=100)
            return len(circles[0]) if circles is not None else 0
        except Exception:
            return 0
    
    def compare_with_references(self, user_image_base64: str) -> List[Dict[str, Any]]:
        """Compare user image with reference images"""
        try:
            # Decode user image
            image_data = base64.b64decode(user_image_base64)
            nparr = np.frombuffer(image_data, np.uint8)
            user_img = cv2.imdecode(nparr, cv2.IMREAD_COLOR)
            
            if user_img is None:
                return []
            
            # Extract features from user image
            user_features = self.extract_visual_features(user_img)
            
            matches = []
            
            # Compare with each reference species
            for species, ref_images in self.reference_images.items():
                for ref_img_data in ref_images:
                    ref_features = ref_img_data['features']
                    
                    # Calculate similarity score
                    similarity = self.calculate_similarity(user_features, ref_features)
                    
                    if similarity > 0.3:  # Threshold for potential matches
                        matches.append({
                            'species': species,
                            'similarity_score': similarity,
                            'reference_filename': ref_img_data['filename'],
                            'matching_features': self.get_matching_features(user_features, ref_features)
                        })
            
            # Sort by similarity score
            matches.sort(key=lambda x: x['similarity_score'], reverse=True)
            return matches[:5]  # Top 5 matches
            
        except Exception as e:
            return [{'error': f"Comparison failed: {e}"}]
    
    def calculate_similarity(self, features1: Dict, features2: Dict) -> float:
        """Calculate similarity between two feature sets"""
        try:
            similarity_score = 0.0
            total_weight = 0.0
            
            # Color similarity
            if 'dominant_colors' in features1 and 'dominant_colors' in features2:
                common_colors = set(features1['dominant_colors']) & set(features2['dominant_colors'])
                color_similarity = len(common_colors) / max(len(features1['dominant_colors']), len(features2['dominant_colors']))
                similarity_score += color_similarity * 0.4
                total_weight += 0.4
            
            # Texture similarity
            if 'texture_score' in features1 and 'texture_score' in features2:
                texture_diff = abs(features1['texture_score'] - features2['texture_score'])
                texture_similarity = max(0, 1 - (texture_diff / 100))
                similarity_score += texture_similarity * 0.3
                total_weight += 0.3
            
            # Edge density similarity
            if 'edge_density' in features1 and 'edge_density' in features2:
                edge_diff = abs(features1['edge_density'] - features2['edge_density'])
                edge_similarity = max(0, 1 - (edge_diff / 0.5))
                similarity_score += edge_similarity * 0.2
                total_weight += 0.2
            
            # Circular pattern similarity
            if 'circular_patterns' in features1 and 'circular_patterns' in features2:
                if features1['circular_patterns'] > 0 and features2['circular_patterns'] > 0:
                    similarity_score += 0.1
                total_weight += 0.1
            
            return similarity_score / total_weight if total_weight > 0 else 0.0
            
        except Exception:
            return 0.0
    
    def get_matching_features(self, features1: Dict, features2: Dict) -> List[str]:
        """Get description of matching features"""
        matches = []
        
        try:
            # Color matches
            if 'dominant_colors' in features1 and 'dominant_colors' in features2:
                common_colors = set(features1['dominant_colors']) & set(features2['dominant_colors'])
                if common_colors:
                    matches.append(f"Similar colors: {', '.join(common_colors)}")
            
            # Texture matches
            if 'texture_score' in features1 and 'texture_score' in features2:
                if abs(features1['texture_score'] - features2['texture_score']) < 20:
                    matches.append("Similar texture complexity")
            
            # Pattern matches
            if features1.get('circular_patterns', 0) > 0 and features2.get('circular_patterns', 0) > 0:
                matches.append("Both show circular colony patterns")
            
        except Exception:
            pass
        
        return matches
    
    def get_available_species(self) -> List[str]:
        """Get list of species with reference images"""
        return list(self.reference_images.keys())