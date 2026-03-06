# Test AI Model

import unittest
import sys
import os

sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

from ai_engine.inference.threat_detection import ThreatDetector
from ai_engine.inference.risk_prediction import RiskPredictor

class TestAIModel(unittest.TestCase):
    """Test AI model functionality"""
    
    def setUp(self):
        """Set up test fixtures"""
        self.threat_detector = ThreatDetector()
        self.risk_predictor = RiskPredictor()
    
    def test_threat_detection_initialization(self):
        """Test threat detector initialization"""
        self.assertIsNotNone(self.threat_detector)
    
    def test_risk_prediction_initialization(self):
        """Test risk predictor initialization"""
        self.assertIsNotNone(self.risk_predictor)
    
    def test_threat_detection_without_model(self):
        """Test threat detection without loaded model"""
        with self.assertRaises(Exception):
            self.threat_detector.detect_threat([1, 2, 3])
    
    def test_risk_prediction_without_model(self):
        """Test risk prediction without loaded model"""
        with self.assertRaises(Exception):
            self.risk_predictor.predict_risk([1, 2, 3])

if __name__ == '__main__':
    unittest.main()
