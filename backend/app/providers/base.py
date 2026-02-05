from abc import ABC, abstractmethod
from typing import Dict, List, Any

class ProviderBase(ABC):
    """Base class for carrier providers"""
    
    @abstractmethod
    def provider_name(self) -> str:
        """Return provider name"""
        pass
    
    @abstractmethod
    def required_credential_fields(self) -> List[str]:
        """Return list of required credential field names"""
        pass
    
    @abstractmethod
    def test_credentials(self, credentials: Dict[str, str]) -> Dict[str, Any]:
        """
        Test credentials validity
        Returns: {ok: bool, message: str, meta: dict}
        """
        pass
    
    @abstractmethod
    def list_numbers(self, credentials: Dict[str, str]) -> Dict[str, Any]:
        """
        List available phone numbers
        Returns: {ok: bool, numbers: [{number, friendly_name, capabilities}], message: str}
        """
        pass
    
    @abstractmethod
    def configure_number_webhooks(
        self, 
        credentials: Dict[str, str], 
        phone_number: str, 
        public_base_url: str
    ) -> Dict[str, Any]:
        """
        Configure webhooks for a phone number
        Returns: {ok: bool, message: str, voice_url: str, status_callback_url: str, manual_instructions: list}
        """
        pass
