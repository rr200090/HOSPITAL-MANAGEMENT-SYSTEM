"""
Configuration file for Flask application
Manages email settings and other configurations
"""
import os
from dotenv import load_dotenv

# Load environment variables from .env file
load_dotenv()

class Config:
    """Base configuration class"""
    
    # Flask settings
    SECRET_KEY = os.environ.get('SECRET_KEY') or 'your-secret-key-here-change-in-production'
    SQLALCHEMY_DATABASE_URI = os.environ.get('DATABASE_URI') or 'sqlite:///hospital.db'
    SQLALCHEMY_TRACK_MODIFICATIONS = False
    
    # Email settings
    MAIL_SERVER = os.environ.get('MAIL_SERVER') or 'smtp.gmail.com'
    MAIL_PORT = int(os.environ.get('MAIL_PORT') or 587)
    MAIL_USE_TLS = os.environ.get('MAIL_USE_TLS', 'true').lower() in ['true', 'on', '1']
    MAIL_USE_SSL = os.environ.get('MAIL_USE_SSL', 'false').lower() in ['true', 'on', '1']
    MAIL_USERNAME = os.environ.get('MAIL_USERNAME')
    MAIL_PASSWORD = os.environ.get('MAIL_PASSWORD')
    MAIL_DEFAULT_SENDER = os.environ.get('MAIL_DEFAULT_SENDER') or 'noreply@hospital.com'
    
    # Hospital settings
    HOSPITAL_NAME = os.environ.get('HOSPITAL_NAME') or 'City General Hospital'
    HOSPITAL_ADDRESS = os.environ.get('HOSPITAL_ADDRESS') or '123 Medical Street, Healthcare City'
    HOSPITAL_PHONE = os.environ.get('HOSPITAL_PHONE') or '+1-234-567-8900'
    HOSPITAL_EMAIL = os.environ.get('HOSPITAL_EMAIL') or 'info@hospital.com'
    
    # PDF settings
    PDF_TEMP_FOLDER = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'temp_pdfs')
    
    # Report settings
    REPORTS_FOLDER = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'reports')
    
    # Analytics settings
    ANALYTICS_CACHE_TIMEOUT = 300  # 5 minutes
