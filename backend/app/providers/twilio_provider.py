from typing import Dict, List, Any
from .base import ProviderBase
from twilio.rest import Client
from twilio.base.exceptions import TwilioRestException

class TwilioProvider(ProviderBase):
    """Twilio provider implementation"""
    
    def provider_name(self) -> str:
        return "twilio"
    
    def required_credential_fields(self) -> List[str]:
        return ["account_sid", "auth_token"]
    
    def test_credentials(self, credentials: Dict[str, str]) -> Dict[str, Any]:
        """Test Twilio credentials by fetching account info"""
        try:
            account_sid = credentials.get("account_sid", "").strip()
            auth_token = credentials.get("auth_token", "").strip()
            
            if not account_sid or not auth_token:
                return {
                    "ok": False,
                    "message": "Missing account_sid or auth_token",
                    "meta": {}
                }
            
            client = Client(account_sid, auth_token)
            account = client.api.accounts(account_sid).fetch()
            
            return {
                "ok": True,
                "message": f"Credentials valid for account: {account.friendly_name}",
                "meta": {
                    "account_sid": account.sid,
                    "friendly_name": account.friendly_name,
                    "status": account.status
                }
            }
        except TwilioRestException as e:
            return {
                "ok": False,
                "message": f"Twilio API error: {e.msg}",
                "meta": {"code": e.code}
            }
        except Exception as e:
            return {
                "ok": False,
                "message": f"Error testing credentials: {str(e)}",
                "meta": {}
            }
    
    def list_numbers(self, credentials: Dict[str, str]) -> Dict[str, Any]:
        """List Twilio incoming phone numbers"""
        try:
            account_sid = credentials.get("account_sid", "").strip()
            auth_token = credentials.get("auth_token", "").strip()
            
            client = Client(account_sid, auth_token)
            incoming_numbers = client.incoming_phone_numbers.list()
            
            numbers = []
            for record in incoming_numbers:
                numbers.append({
                    "number": record.phone_number,
                    "friendly_name": record.friendly_name or record.phone_number,
                    "capabilities": {
                        "voice": record.capabilities.get("voice", False),
                        "sms": record.capabilities.get("sms", False),
                        "mms": record.capabilities.get("mms", False)
                    }
                })
            
            if not numbers:
                return {
                    "ok": False,
                    "numbers": [],
                    "message": "No phone numbers found in your Twilio account. Please add a number first."
                }
            
            return {
                "ok": True,
                "numbers": numbers,
                "message": f"Found {len(numbers)} phone number(s)"
            }
        except TwilioRestException as e:
            return {
                "ok": False,
                "numbers": [],
                "message": f"Twilio API error: {e.msg}"
            }
        except Exception as e:
            return {
                "ok": False,
                "numbers": [],
                "message": f"Error listing numbers: {str(e)}"
            }
    
    def configure_number_webhooks(
        self, 
        credentials: Dict[str, str], 
        phone_number: str, 
        public_base_url: str
    ) -> Dict[str, Any]:
        """Configure Twilio webhooks for a phone number"""
        try:
            account_sid = credentials.get("account_sid", "").strip()
            auth_token = credentials.get("auth_token", "").strip()
            
            # Ensure public_base_url doesn't have trailing slash
            public_base_url = public_base_url.rstrip('/')
            
            # Build webhook URLs
            voice_url = f"{public_base_url}/twilio/voice"
            status_callback_url = f"{public_base_url}/webhooks/twilio/call-status"
            
            client = Client(account_sid, auth_token)
            
            # Find the phone number resource
            incoming_numbers = client.incoming_phone_numbers.list(phone_number=phone_number)
            
            if not incoming_numbers:
                return {
                    "ok": False,
                    "message": f"Phone number {phone_number} not found in your Twilio account"
                }
            
            number_resource = incoming_numbers[0]
            
            # Update webhook configuration
            number_resource.update(
                voice_url=voice_url,
                voice_method="POST",
                status_callback=status_callback_url,
                status_callback_method="POST"
            )
            
            return {
                "ok": True,
                "message": f"Successfully configured webhooks for {phone_number}",
                "voice_url": voice_url,
                "status_callback_url": status_callback_url
            }
        except TwilioRestException as e:
            return {
                "ok": False,
                "message": f"Twilio API error: {e.msg}"
            }
        except Exception as e:
            return {
                "ok": False,
                "message": f"Error configuring webhooks: {str(e)}"
            }
