from pydantic import BaseModel, Field
from typing import Dict, List, Optional, Any
from datetime import datetime

class CredentialProfile(BaseModel):
    profile_id: str
    provider: str
    profile_name: str
    credentials_obfuscated: Dict[str, str]
    created_at: str

class CreateProfileRequest(BaseModel):
    profile_name: str
    credentials: Dict[str, str]

class TestCredentialsRequest(BaseModel):
    profile_id: str

class FetchNumbersRequest(BaseModel):
    profile_id: str

class ConfigureWebhookRequest(BaseModel):
    profile_id: str
    phone_number: str
    public_base_url: str

class PhoneNumber(BaseModel):
    number: str
    friendly_name: Optional[str] = None
    capabilities: Optional[Dict[str, bool]] = None

class ProviderResponse(BaseModel):
    ok: bool
    message: Optional[str] = None
    meta: Optional[Dict[str, Any]] = None

class NumbersResponse(BaseModel):
    ok: bool
    numbers: Optional[List[PhoneNumber]] = None
    message: Optional[str] = None

class ConfigureResponse(BaseModel):
    ok: bool
    message: Optional[str] = None
    voice_url: Optional[str] = None
    status_callback_url: Optional[str] = None
    manual_instructions: Optional[List[str]] = None

class ConfiguredNumber(BaseModel):
    provider: str
    phone_number: str
    public_base_url: str
    voice_url: Optional[str] = None
    status_callback_url: Optional[str] = None
    updated_at: str

class WebhookEvent(BaseModel):
    provider: str
    type: str
    received_at: str
    payload: Dict[str, Any]
