import os
from pathlib import Path
from dotenv import load_dotenv

# Load environment variables
load_dotenv()

# Base paths
BASE_DIR = Path(__file__).resolve().parent.parent
DATA_DIR = BASE_DIR / "data"

# Ensure data directory exists
DATA_DIR.mkdir(exist_ok=True)

# Configuration
class Settings:
    # Twilio credentials (optional - can be set via UI)
    TWILIO_ACCOUNT_SID: str = os.getenv("TWILIO_ACCOUNT_SID", "")
    TWILIO_AUTH_TOKEN: str = os.getenv("TWILIO_AUTH_TOKEN", "")
    
    # Storage
    STORAGE_PATH: str = os.getenv("STORAGE_PATH", str(DATA_DIR / "storage.json"))
    
    # Default public base URL
    DEFAULT_PUBLIC_BASE_URL: str = os.getenv("DEFAULT_PUBLIC_BASE_URL", "")
    
    # API settings
    API_TITLE: str = "Carrier Setup Wizard API"
    API_VERSION: str = "1.0.0"
    
    # Server configuration
    DEFAULT_PORT: int = int(os.getenv("BACKEND_PORT", "8000"))
    DEFAULT_HOST: str = os.getenv("BACKEND_HOST", "127.0.0.1")

settings = Settings()
