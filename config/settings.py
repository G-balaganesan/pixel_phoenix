# Configuration Settings

import os
from datetime import timedelta

class Config:
    """Base configuration"""
    
    # Flask
    SECRET_KEY = os.environ.get('SECRET_KEY', 'dev-secret-key')
    DEBUG = False
    TESTING = False
    
    # Database
    DATABASE_URL = os.environ.get('DATABASE_URL', 'sqlite:///defense_data.db')
    
    # API
    API_TITLE = 'Defense System API'
    API_VERSION = '1.0.0'
    
    # Security
    JWT_SECRET = os.environ.get('JWT_SECRET', 'jwt-secret-key')
    JWT_EXPIRATION = timedelta(hours=24)
    
    # AI Models
    MODELS_DIR = os.path.join(os.path.dirname(__file__), '../ai_engine/models')
    THREAT_MODEL_PATH = os.path.join(MODELS_DIR, 'threat_model.pkl')
    RISK_MODEL_PATH = os.path.join(MODELS_DIR, 'risk_model.pkl')
    
    # Logging
    LOG_LEVEL = 'INFO'
    LOG_FILE = 'logs/system_logs.txt'
    
    # CORS
    CORS_ORIGINS = ['http://localhost:3000', 'http://localhost:5000']

class DevelopmentConfig(Config):
    """Development configuration"""
    DEBUG = True
    LOG_LEVEL = 'DEBUG'

class ProductionConfig(Config):
    """Production configuration"""
    DEBUG = False
    LOG_LEVEL = 'WARNING'

class TestingConfig(Config):
    """Testing configuration"""
    TESTING = True
    DATABASE_URL = 'sqlite:///:memory:'

# Select configuration based on environment
CONFIG = os.environ.get('FLASK_ENV', 'development').lower()

if CONFIG == 'production':
    config = ProductionConfig()
elif CONFIG == 'testing':
    config = TestingConfig()
else:
    config = DevelopmentConfig()
