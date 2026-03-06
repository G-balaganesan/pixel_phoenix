# Threat Detection Module

import pickle
import numpy as np

class ThreatDetector:
    """AI-powered threat detection"""
    
    def __init__(self, model_path=None):
        self.model = None
        if model_path:
            self.load_model(model_path)
    
    def load_model(self, model_path):
        """Load trained threat detection model"""
        with open(model_path, 'rb') as f:
            self.model = pickle.load(f)
    
    def detect_threat(self, features):
        """Detect threat from feature vector"""
        if self.model is None:
            raise Exception("Model not loaded")
        
        # Convert features to numpy array
        X = np.array(features).reshape(1, -1)
        prediction = self.model.predict(X)
        probability = self.model.predict_proba(X)
        
        return {
            'is_threat': bool(prediction[0]),
            'confidence': float(probability[0][1])
        }
    
    def batch_detect(self, features_list):
        """Detect threats in batch"""
        results = []
        for features in features_list:
            results.append(self.detect_threat(features))
        return results
