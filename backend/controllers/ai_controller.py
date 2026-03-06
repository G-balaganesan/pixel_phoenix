# AI Controller

from services.ai_service import AIService

class AIController:
    """Controller for AI operations"""
    
    def __init__(self):
        self.service = AIService()
    
    def generate_response(self, input_text):
        """Generate AI response"""
        return self.service.generate_response(input_text)
    
    def analyze_threat(self, threat_data):
        """Analyze threat with AI"""
        return self.service.analyze_threat(threat_data)
    
    def predict_risk(self, features):
        """Predict risk using AI"""
        return self.service.predict_risk(features)
