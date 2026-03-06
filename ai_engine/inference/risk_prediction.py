# Risk Prediction Module

import pickle
import numpy as np

class RiskPredictor:
    """AI-powered risk prediction"""
    
    def __init__(self, model_path=None):
        self.model = None
        if model_path:
            self.load_model(model_path)
    
    def load_model(self, model_path):
        """Load trained risk prediction model"""
        with open(model_path, 'rb') as f:
            self.model = pickle.load(f)
    
    def predict_risk(self, features):
        """Predict risk score from features"""
        if self.model is None:
            raise Exception("Model not loaded")
        
        X = np.array(features).reshape(1, -1)
        risk_score = self.model.predict(X)[0]
        
        # Convert score to risk level
        if risk_score < 0.33:
            risk_level = 'Low'
        elif risk_score < 0.67:
            risk_level = 'Medium'
        else:
            risk_level = 'High'
        
        return {
            'risk_score': float(risk_score),
            'risk_level': risk_level
        }
    
    def get_risk_factors(self, features):
        """Get individual risk factors"""
        # Implementation to return feature importance
        return {}
