"""
Application Configuration
"""
import logging
from typing import Optional

class Settings:
    # Database
    DATABASE_URL: str = "sqlite:///./addresses.db"
    
    # API
    API_TITLE: str = "Address Book API"
    API_VERSION: str = "1.0.0"
    API_DESCRIPTION: str = "A simple address book API with location-based queries"
    
    # Logging
    LOG_LEVEL: str = "INFO"
    LOG_FORMAT: str = "%(asctime)s - %(name)s - %(levelname)s - %(message)s"
    
    # Validation
    MIN_LATITUDE: float = -90.0
    MAX_LATITUDE: float = 90.0
    MIN_LONGITUDE: float = -180.0
    MAX_LONGITUDE: float = 180.0
    MAX_DISTANCE_KM: float = 10000.0  # Maximum search distance

settings = Settings()

# Configure logging
logging.basicConfig(
    level=getattr(logging, settings.LOG_LEVEL),
    format=settings.LOG_FORMAT
)

logger = logging.getLogger(__name__)
