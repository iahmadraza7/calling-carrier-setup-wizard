from typing import Dict, List, Any
from .base import ProviderBase

class VonageProvider(ProviderBase):
    """Vonage provider (demo stub)"""
    
    def provider_name(self) -> str:
        return "vonage"
    
    def required_credential_fields(self) -> List[str]:
        return ["api_key", "api_secret"]
    
    def test_credentials(self, credentials: Dict[str, str]) -> Dict[str, Any]:
        """Demo stub - not implemented"""
        return {
            "ok": False,
            "message": "Demo stub: Vonage credential testing not implemented in this demo",
            "meta": {}
        }
    
    def list_numbers(self, credentials: Dict[str, str]) -> Dict[str, Any]:
        """Demo stub - not implemented"""
        return {
            "ok": False,
            "numbers": [],
            "message": "Demo stub: Vonage number listing not implemented. Please configure webhooks manually in the Vonage dashboard."
        }
    
    def configure_number_webhooks(
        self, 
        credentials: Dict[str, str], 
        phone_number: str, 
        public_base_url: str
    ) -> Dict[str, Any]:
        """Return manual configuration instructions"""
        public_base_url = public_base_url.rstrip('/')
        
        return {
            "ok": False,
            "message": "Vonage requires manual webhook configuration",
            "manual_instructions": [
                "1. Open your Vonage Dashboard at https://dashboard.nexmo.com/",
                "2. Navigate to 'Numbers' > 'Your numbers'",
                f"3. Select your phone number: {phone_number}",
                "4. Under 'Voice' settings:",
                f"   - Set 'Answer URL' to: {public_base_url}/webhooks/vonage/voice",
                f"   - Set 'Event URL' to: {public_base_url}/webhooks/vonage/call-status",
                "5. Set both methods to 'POST'",
                "6. Click 'Save' to apply changes"
            ]
        }
