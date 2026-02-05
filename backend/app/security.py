"""Security utilities for webhook verification"""
from typing import Optional
from twilio.request_validator import RequestValidator
from fastapi import Request, HTTPException
import os

class WebhookSecurityValidator:
    """Validates incoming webhooks from carriers"""
    
    @staticmethod
    def validate_twilio_request(
        request: Request,
        auth_token: str,
        url: str,
        form_data: dict,
        signature: Optional[str]
    ) -> bool:
        """
        Validate Twilio webhook signature
        
        Args:
            request: FastAPI request object
            auth_token: Twilio auth token
            url: The full URL of the webhook endpoint
            form_data: Form data from the request
            signature: X-Twilio-Signature header value
            
        Returns:
            bool: True if valid, False otherwise
        """
        if not signature:
            return False
        
        validator = RequestValidator(auth_token)
        return validator.validate(url, form_data, signature)
    
    @staticmethod
    def validate_vonage_signature(
        request_body: bytes,
        signature: Optional[str],
        signature_secret: str
    ) -> bool:
        """
        Validate Vonage webhook signature (JWT-based)
        
        Note: This is a stub for the demo. In production, you would:
        1. Parse the JWT from the Authorization header
        2. Verify using your signature secret
        3. Check timestamp to prevent replay attacks
        
        Args:
            request_body: Raw request body bytes
            signature: Authorization header value
            signature_secret: Vonage signature secret
            
        Returns:
            bool: True if valid
        """
        # Demo stub - in production, implement JWT verification
        return True
    
    @staticmethod
    def validate_signalwire_signature(
        auth_token: str,
        url: str,
        form_data: dict,
        signature: Optional[str]
    ) -> bool:
        """
        Validate SignalWire webhook signature
        
        SignalWire uses the same validation as Twilio (HMAC-SHA1)
        since it's Twilio-compatible
        
        Args:
            auth_token: SignalWire auth token
            url: The full URL of the webhook endpoint
            form_data: Form data from the request
            signature: X-SignalWire-Signature header value
            
        Returns:
            bool: True if valid
        """
        if not signature:
            return False
        
        # SignalWire uses Twilio-compatible signature validation
        validator = RequestValidator(auth_token)
        return validator.validate(url, form_data, signature)
