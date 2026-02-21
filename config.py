"""
Configuration settings for the Organization Member Management System.
"""

import os

class Config:
    """Application configuration class."""
    
    # Database configuration
    DATABASE_PATH = os.path.join(os.path.dirname(__file__), "organization.db")
    
    # Application settings
    APP_NAME = "Organization Member Management System"
    APP_VERSION = "1.0.0"
    WINDOW_WIDTH = 1200
    WINDOW_HEIGHT = 700
    
    # UI settings
    DEFAULT_THEME = "dark"  # Options: "dark", "light"
    
    # Security settings
    MIN_PASSWORD_LENGTH = 6
    DEFAULT_ADMIN_USERNAME = "admin"
    DEFAULT_ADMIN_PASSWORD = "admin123"
    
    # Animation settings
    ANIMATION_DURATION = 300  # milliseconds
    FADE_IN_DURATION = 200
    FADE_OUT_DURATION = 200