# Database Connection Module

import sqlite3
import os

class DatabaseConnection:
    """Handle database connections and operations"""
    
    def __init__(self, db_path='defense_data.db'):
        self.db_path = db_path
        self.connection = None
    
    def connect(self):
        """Connect to database"""
        self.connection = sqlite3.connect(self.db_path)
        self.connection.row_factory = sqlite3.Row
        return self.connection
    
    def disconnect(self):
        """Disconnect from database"""
        if self.connection:
            self.connection.close()
    
    def execute_query(self, query, params=None):
        """Execute SQL query"""
        cursor = self.connection.cursor()
        if params:
            cursor.execute(query, params)
        else:
            cursor.execute(query)
        return cursor
    
    def fetch_all(self, query, params=None):
        """Fetch all results"""
        cursor = self.execute_query(query, params)
        return cursor.fetchall()
    
    def fetch_one(self, query, params=None):
        """Fetch single result"""
        cursor = self.execute_query(query, params)
        return cursor.fetchone()
    
    def commit(self):
        """Commit changes"""
        if self.connection:
            self.connection.commit()

if __name__ == "__main__":
    db = DatabaseConnection()
    db.connect()
    print("Database connection initialized")
    db.disconnect()
