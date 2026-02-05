from fastapi import APIRouter, Response

router = APIRouter()

@router.post("/signalwire/voice")
async def signalwire_voice_webhook():
    """Handle incoming SignalWire voice calls with TwiML"""
    twiml = """<?xml version="1.0" encoding="UTF-8"?>
<Response>
    <Say voice="alice">Hello. SignalWire webhook is configured successfully. Goodbye.</Say>
    <Hangup/>
</Response>"""
    
    return Response(content=twiml, media_type="application/xml")
