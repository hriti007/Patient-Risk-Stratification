import os
from datetime import timedelta

class Config:
    """Application configuration"""

    # Flask
    SECRET_KEY = os.environ.get('SECRET_KEY') or 'dev-secret-key-change-in-production'
    DEBUG = os.environ.get('FLASK_DEBUG', 'True') == 'True'

    # Database
    DATABASE_PATH = os.path.join(os.path.dirname(__file__), 'neurorisk.db')

    # CORS
    CORS_ORIGINS = ['http://localhost:5173', 'http://localhost:3000']

    # API
    API_PREFIX = '/api'

    # JWT (for future authentication)
    JWT_SECRET_KEY = os.environ.get('JWT_SECRET_KEY') or 'jwt-secret-key'
    JWT_ACCESS_TOKEN_EXPIRES = timedelta(hours=1)
