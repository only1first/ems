# image_generator.py - Build basic image generation
import numpy as np
import matplotlib.pyplot as plt
from sklearn.cluster import KMeans
import cv2

class SimpleImageGenerator:
    def __init__(self):
        self.face_templates = self.create_face_templates()
        
    def create_face_templates(self):
        # Create basic face templates
        templates = {
            'male': self.create_male_template(),
            'female': self.create_female_template(),
            'young': self.create_young_template(),
            'old': self.create_old_template()
        }
        return templates
    
    def create_male_template(self):
        # Generate basic male face pattern
        face = np.zeros((128, 128, 3))
        # Add face oval
        cv2.ellipse(face, (64, 64), (40, 50), 0, 0, 360, (255, 220, 180), -1)
        # Add eyes
        cv2.ellipse(face, (45, 45), (8, 5), 0, 0, 360, (0, 0, 0), -1)
        cv2.ellipse(face, (83, 45), (8, 5), 0, 0, 360, (0, 0, 0), -1)
        # Add mouth
        cv2.ellipse(face, (64, 80), (15, 5), 0, 0, 360, (150, 0, 0), -1)
        return face
    
    def create_female_template(self):
        face = np.zeros((128, 128, 3))
        cv2.ellipse(face, (64, 64), (35, 45), 0, 0, 360, (255, 200, 180), -1)
        cv2.ellipse(face, (45, 45), (7, 4), 0, 0, 360, (0, 0, 0), -1)
        cv2.ellipse(face, (83, 45), (7, 4), 0, 0, 360, (0, 0, 0), -1)
        cv2.ellipse(face, (64, 75), (12, 4), 0, 0, 360, (200, 0, 0), -1)
        return face
    
    def generate_face(self, description):
        # Simple rule-based face generation
        face = np.zeros((128, 128, 3))
        
        if 'male' in description.lower():
            base = self.face_templates['male'].copy()
        else:
            base = self.face_templates['female'].copy()
            
        # Modify based on description
        if 'young' in description.lower():
            base = cv2.resize(base, (128, 128))
        elif 'old' in description.lower():
            # Add wrinkles
            for i in range(20):
                x, y = np.random.randint(30, 98, 2)
                cv2.line(base, (x, y), (x+5, y+2), (100, 100, 100), 1)
                
        if 'smiling' in description.lower():
            # Change mouth to smile
            cv2.ellipse(base, (64, 85), (15, 8), 0, 0, 180, (150, 0, 0), 3)
            
        return base