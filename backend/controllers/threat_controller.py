# Threat Controller

from services.threat_service import ThreatService

class ThreatController:
    """Controller for threat operations"""
    
    def __init__(self):
        self.service = ThreatService()
    
    def get_threats(self):
        """Get all threats"""
        return self.service.get_all_threats()
    
    def create_threat(self, threat_data):
        """Create new threat record"""
        return self.service.add_threat(threat_data)
    
    def update_threat(self, threat_id, threat_data):
        """Update threat record"""
        return self.service.update_threat(threat_id, threat_data)
    
    def delete_threat(self, threat_id):
        """Delete threat record"""
        return self.service.delete_threat(threat_id)
