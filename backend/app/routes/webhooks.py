from fastapi import APIRouter, Request
from typing import Optional
from app.models import WebhookEvent
from app.storage import storage

router = APIRouter()

@router.post("/webhooks/twilio/call-status")
async def twilio_call_status(request: Request):
    """Receive Twilio call status webhooks"""
    try:
        form_data = await request.form()
        payload = dict(form_data)
        
        # Store webhook event
        storage.add_webhook_event(
            provider="twilio",
            event_type="call-status",
            payload=payload
        )
        
        return {"received": True}
    except Exception as e:
        return {"received": False, "error": str(e)}

@router.post("/webhooks/twilio/call-event")
async def twilio_call_event(request: Request):
    """Receive Twilio call event webhooks"""
    try:
        form_data = await request.form()
        payload = dict(form_data)
        
        # Store webhook event
        storage.add_webhook_event(
            provider="twilio",
            event_type="call-event",
            payload=payload
        )
        
        return {"received": True}
    except Exception as e:
        return {"received": False, "error": str(e)}

@router.post("/webhooks/signalwire/call-status")
async def signalwire_call_status(request: Request):
    """Receive SignalWire call status webhooks"""
    try:
        form_data = await request.form()
        payload = dict(form_data)
        
        # Store webhook event
        storage.add_webhook_event(
            provider="signalwire",
            event_type="call-status",
            payload=payload
        )
        
        return {"received": True}
    except Exception as e:
        return {"received": False, "error": str(e)}

@router.get("/webhooks")
async def list_webhooks(provider: Optional[str] = None, limit: int = 50):
    """List webhook events"""
    try:
        events = storage.list_webhook_events(provider=provider, limit=limit)
        return {"events": events}
    except Exception as e:
        return {"events": [], "error": str(e)}

