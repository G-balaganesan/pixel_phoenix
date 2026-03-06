# Feature Extractor

import numpy as np

class FeatureExtractor:
    """Extract features from raw data for AI models"""
    
    @staticmethod
    def extract_from_sensor_data(sensor_data):
        """Extract features from sensor readings"""
        features = []
        
        # Extract various statistical features
        if isinstance(sensor_data, list):
            features.append(np.mean(sensor_data))
            features.append(np.std(sensor_data))
            features.append(np.max(sensor_data))
            features.append(np.min(sensor_data))
        
        return np.array(features)
    
    @staticmethod
    def extract_from_network_traffic(traffic_data):
        """Extract features from network traffic"""
        features = []
        
        # Extract network-related features
        features.append(traffic_data.get('packet_count', 0))
        features.append(traffic_data.get('bytes_transferred', 0))
        features.append(traffic_data.get('avg_packet_size', 0))
        
        return np.array(features)
    
    @staticmethod
    def extract_from_system_logs(log_data):
        """Extract features from system logs"""
        features = []
        
        # Extract log-related features
        features.append(len(log_data.get('error_count', 0)))
        features.append(len(log_data.get('warning_count', 0)))
        
        return np.array(features)
    
    @staticmethod
    def normalize_features(features):
        """Normalize feature vector"""
        return (features - np.mean(features)) / np.std(features)
