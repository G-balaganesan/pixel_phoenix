# Insert Sample Sensor Data

import sqlite3
from datetime import datetime

class SensorDataInserter:
    """Insert sensor data into database"""
    
    @staticmethod
    def insert_sensor_reading(db_path, sensor_id, reading):
        """Insert a single sensor reading"""
        conn = sqlite3.connect(db_path)
        cursor = conn.cursor()
        
        cursor.execute('''
            INSERT INTO sensor_data (sensor_id, reading, timestamp)
            VALUES (?, ?, ?)
        ''', (sensor_id, reading, datetime.now()))
        
        conn.commit()
        conn.close()
    
    @staticmethod
    def insert_batch_readings(db_path, readings):
        """Insert multiple sensor readings"""
        conn = sqlite3.connect(db_path)
        cursor = conn.cursor()
        
        for sensor_id, reading in readings:
            cursor.execute('''
                INSERT INTO sensor_data (sensor_id, reading, timestamp)
                VALUES (?, ?, ?)
            ''', (sensor_id, reading, datetime.now()))
        
        conn.commit()
        conn.close()
    
    @staticmethod
    def generate_sample_data(db_path):
        """Generate sample sensor data"""
        sample_data = [
            ('sensor_1', 45.2),
            ('sensor_2', 67.8),
            ('sensor_3', 23.5),
            ('sensor_4', 89.1),
            ('sensor_5', 34.6)
        ]
        
        SensorDataInserter.insert_batch_readings(db_path, sample_data)
        print("Sample sensor data inserted")

if __name__ == "__main__":
    SensorDataInserter.generate_sample_data('defense_data.db')
