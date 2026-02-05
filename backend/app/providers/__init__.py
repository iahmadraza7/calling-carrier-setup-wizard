from .base import ProviderBase
from .twilio_provider import TwilioProvider
from .vonage_provider import VonageProvider
from .signalwire_provider import SignalWireProvider

# Provider registry
PROVIDERS = {
    "twilio": TwilioProvider(),
    "vonage": VonageProvider(),
    "signalwire": SignalWireProvider()
}

def get_provider(provider_name: str) -> ProviderBase:
    """Get provider by name"""
    provider = PROVIDERS.get(provider_name.lower())
    if not provider:
        raise ValueError(f"Unknown provider: {provider_name}")
    return provider
