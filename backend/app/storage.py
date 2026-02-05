import json
import uuid
from pathlib import Path
from typing import Dict, List, Optional, Any
from datetime import datetime
from app.config import settings

# In-memory cache for actual credentials (not persisted)
_credential_cache: Dict[str, Dict[str, str]] = {}

class Storage:
    def __init__(self, storage_path: str):
        self.storage_path = Path(storage_path)
        self.data = self._load()
    
    def _load(self) -> Dict:
        """Load data from JSON file"""
        if self.storage_path.exists():
            try:
                with open(self.storage_path, 'r') as f:
                    return json.load(f)
            except Exception as e:
                print(f"Warning: Failed to load storage: {e}")
                return self._default_data()
        return self._default_data()
    
    def _default_data(self) -> Dict:
        """Return default storage structure"""
        return {
            "providers": {},
            "configs": [],
            "webhooks": []
        }
    
    def _save(self):
        """Save data to JSON file"""
        self.storage_path.parent.mkdir(parents=True, exist_ok=True)
        with open(self.storage_path, 'w') as f:
            json.dump(self.data, f, indent=2)
    
    def _obfuscate_credentials(self, credentials: Dict[str, str]) -> Dict[str, str]:
        """Obfuscate sensitive credentials for storage"""
        obfuscated = {}
        for key, value in credentials.items():
            if len(value) > 4:
                obfuscated[key] = "****" + value[-4:]
            else:
                obfuscated[key] = "****"
        return obfuscated
    
    def save_credentials(self, provider: str, profile_name: str, credentials: Dict[str, str]) -> str:
        """Save credentials and return profile ID"""
        profile_id = str(uuid.uuid4())
        
        # Store obfuscated version
        if provider not in self.data["providers"]:
            self.data["providers"][provider] = []
        
        profile = {
            "profile_id": profile_id,
            "provider": provider,
            "profile_name": profile_name,
            "credentials_obfuscated": self._obfuscate_credentials(credentials),
            "created_at": datetime.utcnow().isoformat()
        }
        
        self.data["providers"][provider].append(profile)
        self._save()
        
        # Store actual credentials in memory cache
        _credential_cache[profile_id] = credentials.copy()
        
        return profile_id
    
    def get_credentials(self, provider: str, profile_id: str) -> Dict[str, str]:
        """Get credentials from in-memory cache"""
        if profile_id not in _credential_cache:
            raise ValueError(
                f"Credentials not found in cache. Profile may have been created in a previous session. "
                f"Please create a new profile or restart the backend."
            )
        return _credential_cache[profile_id].copy()
    
    def list_profiles(self, provider: str) -> List[Dict]:
        """List all profiles for a provider (without secrets)"""
        return self.data["providers"].get(provider, [])
    
    def save_configured_number(
        self, 
        provider: str, 
        phone_number: str, 
        public_base_url: str,
        voice_url: Optional[str] = None,
        status_callback_url: Optional[str] = None
    ):
        """Save a configured number"""
        # Remove existing config for this number if exists
        self.data["configs"] = [
            c for c in self.data["configs"] 
            if not (c["provider"] == provider and c["phone_number"] == phone_number)
        ]
        
        config = {
            "provider": provider,
            "phone_number": phone_number,
            "public_base_url": public_base_url,
            "voice_url": voice_url,
            "status_callback_url": status_callback_url,
            "updated_at": datetime.utcnow().isoformat()
        }
        
        self.data["configs"].append(config)
        self._save()
    
    def list_configured_numbers(self) -> List[Dict]:
        """List all configured numbers"""
        return self.data["configs"]
    
    def add_webhook_event(self, provider: str, event_type: str, payload: Dict[str, Any]):
        """Add a webhook event (keep last 50)"""
        # Truncate long strings in payload
        truncated_payload = {}
        for key, value in payload.items():
            if isinstance(value, str) and len(value) > 200:
                truncated_payload[key] = value[:200] + "..."
            else:
                truncated_payload[key] = value
        
        event = {
            "provider": provider,
            "type": event_type,
            "received_at": datetime.utcnow().isoformat(),
            "payload": truncated_payload
        }
        
        self.data["webhooks"].insert(0, event)
        
        # Keep only last 50
        self.data["webhooks"] = self.data["webhooks"][:50]
        
        self._save()
    
    def list_webhook_events(self, provider: Optional[str] = None, limit: int = 50) -> List[Dict]:
        """List webhook events"""
        events = self.data["webhooks"]
        
        if provider:
            events = [e for e in events if e["provider"] == provider]
        
        return events[:limit]

# Global storage instance
storage = Storage(settings.STORAGE_PATH)
