# Test API Endpoints

import unittest
import json
import sys
import os

sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

from backend.main import app

class TestAPI(unittest.TestCase):
    """Test API endpoints"""
    
    def setUp(self):
        """Set up test client"""
        self.app = app
        self.client = self.app.test_client()
        self.app.config['TESTING'] = True
    
    def test_home_endpoint(self):
        """Test home endpoint"""
        response = self.client.get('/')
        self.assertEqual(response.status_code, 200)
        data = json.loads(response.data)
        self.assertIn('status', data)
    
    def test_threat_list_endpoint(self):
        """Test threat list endpoint"""
        response = self.client.get('/api/threat/list')
        self.assertEqual(response.status_code, 200)
    
    def test_threat_overview_endpoint(self):
        """Test threat overview endpoint"""
        response = self.client.get('/api/threat/overview')
        self.assertEqual(response.status_code, 200)
    
    def test_404_not_found(self):
        """Test 404 error handling"""
        response = self.client.get('/nonexistent')
        self.assertEqual(response.status_code, 404)

if __name__ == '__main__':
    unittest.main()
