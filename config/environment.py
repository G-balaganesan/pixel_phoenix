# Environment Configuration

import os
from dotenv import load_dotenv

# Load environment variables from .env file
load_dotenv()

class Environment:
    """Environment variables handler"""
    
    # Database
    DB_HOST = os.getenv('DB_HOST', 'localhost')
    DB_PORT = os.getenv('DB_PORT', '5432')
    DB_NAME = os.getenv('DB_NAME', 'defense_db')
    DB_USER = os.getenv('DB_USER', 'user')
    DB_PASSWORD = os.getenv('DB_PASSWORD', 'password')
    
    # API
    API_HOST = os.getenv('API_HOST', '0.0.0.0')
    API_PORT = int(os.getenv('API_PORT', '5000'))
    API_DEBUG = os.getenv('API_DEBUG', 'False').lower() == 'true'
    
    # Security
    SECRET_KEY = os.getenv('SECRET_KEY', 'dev-secret-key')
    JWT_SECRET = os.getenv('JWT_SECRET', 'jwt-secret-key')
    
    # AI
    AI_MODEL_PATH = os.getenv('AI_MODEL_PATH', 'ai_engine/models')
    
    # Logging
    LOG_LEVEL = os.getenv('LOG_LEVEL', 'INFO')
    LOG_FILE = os.getenv('LOG_FILE', 'logs/system_logs.txt')
    
    @classmethod
    def get_connection_string(cls):
        """Get database connection string"""
        return f"postgresql://{cls.DB_USER}:{cls.DB_PASSWORD}@{cls.DB_HOST}:{cls.DB_PORT}/{cls.DB_NAME}"
    
    @classmethod
    def get_api_url(cls):
        """Get API URL"""
        return f"http://{cls.API_HOST}:{cls.API_PORT}"

if __name__ == "__main__":
    print(f"API runs on {Environment.get_api_url()}")
