from fastapi import APIRouter, HTTPException
from typing import List, Dict, Any
from app.models import (
    CreateProfileRequest, 
    TestCredentialsRequest, 
    FetchNumbersRequest,
    ConfigureWebhookRequest,
    CredentialProfile,
    ProviderResponse,
    NumbersResponse,
    ConfigureResponse,
    ConfiguredNumber
)
from app.storage import storage
from app.providers import get_provider, PROVIDERS

router = APIRouter()

@router.get("/providers")
async def list_providers() -> Dict[str, Any]:
    """List all available providers"""
    return {
        "providers": list(PROVIDERS.keys()),
        "count": len(PROVIDERS)
    }

@router.get("/providers/{provider}")
async def get_provider_info(provider: str) -> Dict[str, Any]:
    """Get information about a specific provider"""
    try:
        provider_instance = get_provider(provider)
        return {
            "provider": provider_instance.provider_name(),
            "required_fields": provider_instance.required_credential_fields()
        }
    except ValueError as e:
        raise HTTPException(status_code=404, detail=str(e))

@router.post("/providers/{provider}/profiles")
async def create_profile(provider: str, request: CreateProfileRequest):
    """Create a new credential profile for a provider"""
    try:
        # Validate provider exists
        provider_instance = get_provider(provider)
        
        # Validate required fields
        required_fields = provider_instance.required_credential_fields()
        missing_fields = [f for f in required_fields if f not in request.credentials]
        
        if missing_fields:
            raise HTTPException(
                status_code=400,
                detail=f"Missing required credential fields: {', '.join(missing_fields)}"
            )
        
        # Save credentials
        profile_id = storage.save_credentials(
            provider=provider,
            profile_name=request.profile_name,
            credentials=request.credentials
        )
        
        return {
            "ok": True,
            "profile_id": profile_id,
            "message": f"Profile '{request.profile_name}' created successfully"
        }
    except ValueError as e:
        raise HTTPException(status_code=400, detail=str(e))
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Error creating profile: {str(e)}")

@router.get("/providers/{provider}/profiles")
async def list_profiles(provider: str) -> List[CredentialProfile]:
    """List all profiles for a provider (without secrets)"""
    try:
        profiles = storage.list_profiles(provider)
        return profiles
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Error listing profiles: {str(e)}")

@router.post("/providers/{provider}/test")
async def test_credentials(provider: str, request: TestCredentialsRequest) -> ProviderResponse:
    """Test provider credentials"""
    try:
        provider_instance = get_provider(provider)
        
        # Get credentials from cache
        credentials = storage.get_credentials(provider, request.profile_id)
        
        # Test credentials
        result = provider_instance.test_credentials(credentials)
        
        return ProviderResponse(**result)
    except ValueError as e:
        raise HTTPException(status_code=400, detail=str(e))
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Error testing credentials: {str(e)}")

@router.post("/providers/{provider}/numbers")
async def fetch_numbers(provider: str, request: FetchNumbersRequest) -> NumbersResponse:
    """Fetch available phone numbers from provider"""
    try:
        provider_instance = get_provider(provider)
        
        # Get credentials from cache
        credentials = storage.get_credentials(provider, request.profile_id)
        
        # Fetch numbers
        result = provider_instance.list_numbers(credentials)
        
        return NumbersResponse(**result)
    except ValueError as e:
        raise HTTPException(status_code=400, detail=str(e))
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Error fetching numbers: {str(e)}")

@router.post("/providers/{provider}/configure")
async def configure_webhooks(provider: str, request: ConfigureWebhookRequest) -> ConfigureResponse:
    """Configure webhooks for a phone number"""
    try:
        provider_instance = get_provider(provider)
        
        # Get credentials from cache
        credentials = storage.get_credentials(provider, request.profile_id)
        
        # Configure webhooks
        result = provider_instance.configure_number_webhooks(
            credentials=credentials,
            phone_number=request.phone_number,
            public_base_url=request.public_base_url
        )
        
        # If successful, save configuration
        if result.get("ok"):
            storage.save_configured_number(
                provider=provider,
                phone_number=request.phone_number,
                public_base_url=request.public_base_url,
                voice_url=result.get("voice_url"),
                status_callback_url=result.get("status_callback_url")
            )
        
        return ConfigureResponse(**result)
    except ValueError as e:
        raise HTTPException(status_code=400, detail=str(e))
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Error configuring webhooks: {str(e)}")

@router.get("/configs")
async def list_configured_numbers() -> List[ConfiguredNumber]:
    """List all configured phone numbers"""
    try:
        configs = storage.list_configured_numbers()
        return configs
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Error listing configurations: {str(e)}")
