#!/usr/bin/env python
# -*- coding: utf-8 -*-

"""
Run Defense System Server

This script starts the Flask backend server for the Defense System.
"""

import os
import sys
from pathlib import Path

# Add project root to Python path
project_root = Path(__file__).parent
sys.path.insert(0, str(project_root))

# Set environment variables
os.environ.setdefault('FLASK_ENV', 'development')
os.environ.setdefault('FLASK_APP', 'backend.main')

from backend.main import app
from database.create_tables import DatabaseSetup
from config.environment import Environment

def initialize_system():
    """Initialize the system before running"""
    print("Initializing Defense System...")
    
    # Create database tables
    db_path = 'defense_data.db'
    if not os.path.exists(db_path):
        print(f"Creating database at {db_path}...")
        DatabaseSetup.create_tables(db_path)
    
    print("System initialized successfully!")

def main():
    """Main entry point"""
    print("=" * 60)
    print("Defense System Server")
    print("=" * 60)
    
    # Initialize system
    initialize_system()
    
    # Start server
    host = Environment.API_HOST
    port = Environment.API_PORT
    debug = Environment.API_DEBUG
    
    print(f"\nStarting server on {host}:{port}")
    print(f"Debug mode: {debug}")
    print(f"Visit http://localhost:{port} to access the API")
    print("=" * 60)
    
    app.run(host=host, port=port, debug=debug)

if __name__ == '__main__':
    main()
