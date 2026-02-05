from typing import Dict, List, Any
import requests
import base64
import json
from .base import ProviderBase

class SignalWireProvider(ProviderBase):
    """SignalWire provider implementation using LaML API (Twilio-compatible)"""
    
    def provider_name(self) -> str:
        return "signalwire"
    
    def required_credential_fields(self) -> List[str]:
        # Updated to match UI expectation
        return ["space_url", "project_id", "api_token"]
    
    def _get_base_url(self, space_url: str, project_id: str) -> str:
        """Construct the LaML API base URL"""
        # Clean up space URL
        space = space_url.replace("https://", "").replace("http://", "").rstrip("/")
        # Verify if space includes signalwire.com, if not append it
        if "." not in space:
            space = f"{space}.signalwire.com"
        return f"https://{space}/api/laml/2010-04-01/Accounts/{project_id}"
    
    def _validate_credentials(self, credentials: Dict[str, str]) -> Dict[str, Any]:
        """Validate credential format"""
        space_url = credentials.get("space_url", "").strip()
        project_id = credentials.get("project_id", "").strip()
        api_token = credentials.get("api_token", "").strip()
        
        if not space_url or not project_id or not api_token:
            return {"ok": False, "message": "Missing required credentials"}
            
        return {
            "ok": True, 
            "space_url": space_url, 
            "project_id": project_id, 
            "api_token": api_token
        }
    
    def test_credentials(self, credentials: Dict[str, str]) -> Dict[str, Any]:
        """Test credentials by initializing a client check"""
        val = self._validate_credentials(credentials)
        if not val["ok"]:
            return val
            
        url = f"{self._get_base_url(val['space_url'], val['project_id'])}/IncomingPhoneNumbers.json?PageSize=1"
        
        try:
            response = requests.get(
                url,
                auth=(val['project_id'], val['api_token']),
                timeout=10
            )
            
            if response.status_code == 200:
                return {
                    "ok": True,
                    "message": "Successfully connected to SignalWire!"
                }
            elif response.status_code in [401, 403]:
                return {
                    "ok": False,
                    "message": "Authentication failed. Check Project ID and API Token."
                }
            else:
                return {
                    "ok": False,
                    "message": f"Connection failed: {response.status_code} - {response.text}"
                }
        except Exception as e:
            return {
                "ok": False,
                "message": f"Connection error: {str(e)}"
            }
    
    def list_numbers(self, credentials: Dict[str, str]) -> Dict[str, Any]:
        """List incoming phone numbers"""
        val = self._validate_credentials(credentials)
        if not val["ok"]:
            return {"ok": False, "numbers": [], "message": val["message"]}
            
        url = f"{self._get_base_url(val['space_url'], val['project_id'])}/IncomingPhoneNumbers.json"
        
        try:
            response = requests.get(
                url,
                auth=(val['project_id'], val['api_token']),
                timeout=10
            )
            
            if response.status_code == 200:
                data = response.json()
                numbers = []
                for num in data.get("incoming_phone_numbers", []):
                    numbers.append({
                        "sid": num["sid"],
                        "friendly_name": num.get("friendly_name", num["phone_number"]),
                        "phone_number": num["phone_number"],
                        "capabilities": num.get("capabilities", {})
                    })
                return {
                    "ok": True,
                    "numbers": numbers,
                    "message": f"Found {len(numbers)} numbers"
                }
            else:
                return {
                    "ok": False,
                    "numbers": [],
                    "message": f"Failed to fetch numbers: {response.status_code}"
                }
        except Exception as e:
            return {
                "ok": False,
                "numbers": [],
                "message": f"Error fetching numbers: {str(e)}"
            }
    
    def configure_number_webhooks(
        self, 
        credentials: Dict[str, str], 
        phone_number: str, 
        public_base_url: str
    ) -> Dict[str, Any]:
        """Configure webhooks for a specific number"""
        val = self._validate_credentials(credentials)
        if not val["ok"]:
            return {"ok": False, "message": val["message"]}
            
        # First we need to find the SID for this number
        list_res = self.list_numbers(credentials)
        if not list_res["ok"]:
            return list_res
            
        sid = None
        for num in list_res["numbers"]:
            if num["phone_number"] == phone_number:
                sid = num["sid"]
                break
        
        if not sid:
            return {
                "ok": False, 
                "message": f"Could not find SID for {phone_number}"
            }
            
        # Construct endpoints
        public_base_url = public_base_url.rstrip('/')
        voice_url = f"{public_base_url}/signalwire/voice"
        status_callback = f"{public_base_url}/webhooks/signalwire/call-status"
        
        # Update the number
        url = f"{self._get_base_url(val['space_url'], val['project_id'])}/IncomingPhoneNumbers/{sid}.json"
        
        data = {
            "VoiceUrl": voice_url,
            "VoiceMethod": "POST",
            "StatusCallback": status_callback,
            "StatusCallbackMethod": "POST"
        }
        
        try:
            response = requests.post(
                url,
                data=data,
                auth=(val['project_id'], val['api_token']),
                timeout=10
            )
            
            if response.status_code == 200:
                return {
                    "ok": True,
                    "message": "Successfully configured SignalWire webhooks!",
                    "voice_url": voice_url,
                    "status_callback": status_callback
                }
            else:
                # Fallback to manual instructions
                return {
                    "ok": False,
                    "message": f"Failed to update number: {response.status_code}",
                    "manual_instructions": self._get_manual_instructions(val['space_url'], phone_number, voice_url, status_callback)
                }
        except Exception as e:
            return {
                "ok": False,
                "message": f"Error updating number: {str(e)}",
                "manual_instructions": self._get_manual_instructions(val['space_url'], phone_number, voice_url, status_callback)
            }
            
    def _get_manual_instructions(self, space_url, phone_number, voice_url, status_callback):
        return [
            f"1. Open your SignalWire Space at https://{space_url}",
            "2. Navigate to 'Phone Numbers'",
            f"3. Select number: {phone_number}",
            "4. Edit Voice Settings:",
            f"   - Voice URL: {voice_url}",
            f"   - Status Callback: {status_callback}",
            "5. Save changes"
        ]
