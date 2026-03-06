# Test Database Operations

import unittest
import sqlite3
import os
import sys

sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

from database.db_connection import DatabaseConnection
from database.create_tables import DatabaseSetup

class TestDatabase(unittest.TestCase):
    """Test database operations"""
    
    def setUp(self):
        """Set up test database"""
        self.test_db = 'test_defense_data.db'
        DatabaseSetup.create_tables(self.test_db)
        self.db = DatabaseConnection(self.test_db)
        self.db.connect()
    
    def tearDown(self):
        """Clean up test database"""
        self.db.disconnect()
        if os.path.exists(self.test_db):
            os.remove(self.test_db)
    
    def test_database_connection(self):
        """Test database connection"""
        self.assertIsNotNone(self.db.connection)
    
    def test_insert_user(self):
        """Test inserting user"""
        self.db.execute_query('''
            INSERT INTO users (email, password_hash, role)
            VALUES (?, ?, ?)
        ''', ('test@example.com', 'hash123', 'user'))
        self.db.commit()
        
        result = self.db.fetch_one(
            'SELECT * FROM users WHERE email = ?',
            ('test@example.com',)
        )
        self.assertIsNotNone(result)
    
    def test_insert_threat(self):
        """Test inserting threat"""
        self.db.execute_query('''
            INSERT INTO threats (name, severity, status, description)
            VALUES (?, ?, ?, ?)
        ''', ('Test Threat', 'high', 'detected', 'Test threat'))
        self.db.commit()
        
        result = self.db.fetch_one(
            'SELECT * FROM threats WHERE name = ?',
            ('Test Threat',)
        )
        self.assertIsNotNone(result)

if __name__ == '__main__':
    unittest.main()
