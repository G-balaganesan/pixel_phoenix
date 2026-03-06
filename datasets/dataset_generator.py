# Dataset Generator

import json
import csv
from datetime import datetime, timedelta
import random

class DatasetGenerator:
    """Generate synthetic dataset for training"""
    
    @staticmethod
    def generate_sensor_data(num_samples=1000):
        """Generate synthetic sensor data"""
        data = []
        base_time = datetime.now()
        
        for i in range(num_samples):
            data.append({
                'sensor_id': f'sensor_{random.randint(1, 10)}',
                'value': random.uniform(0, 100),
                'timestamp': (base_time + timedelta(seconds=i)).isoformat(),
                'threat_level': random.choice(['low', 'medium', 'high'])
            })
        
        return data
    
    @staticmethod
    def save_as_json(data, filename):
        """Save data as JSON"""
        with open(filename, 'w') as f:
            json.dump(data, f, indent=2)
        print(f"Data saved to {filename}")
    
    @staticmethod
    def save_as_csv(data, filename):
        """Save data as CSV"""
        if not data:
            return
        
        keys = data[0].keys()
        with open(filename, 'w', newline='') as f:
            writer = csv.DictWriter(f, fieldnames=keys)
            writer.writeheader()
            writer.writerows(data)
        print(f"Data saved to {filename}")
    
    @staticmethod
    def generate_balanced_dataset(num_samples_per_class=500):
        """Generate balanced dataset for threat detection"""
        data = []
        
        for threat_level in ['low', 'medium', 'high']:
            for i in range(num_samples_per_class):
                data.append({
                    'sensor_id': f'sensor_{random.randint(1, 10)}',
                    'value': random.uniform(0, 100),
                    'timestamp': datetime.now().isoformat(),
                    'threat_level': threat_level
                })
        
        return data

if __name__ == "__main__":
    generator = DatasetGenerator()
    data = generator.generate_sensor_data(100)
    generator.save_as_json(data, 'generated_data.json')
    generator.save_as_csv(data, 'generated_data.csv')
