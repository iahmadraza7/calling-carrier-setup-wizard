from fastapi import APIRouter, Response

router = APIRouter()

@router.post("/twilio/voice")
async def twilio_voice_webhook():
    """Handle incoming Twilio voice calls with TwiML"""
    twiml = """<?xml version="1.0" encoding="UTF-8"?>
<Response>
    <Say voice="alice">Hello. Twilio webhook is configured successfully. Goodbye.</Say>
    <Hangup/>
</Response>"""
    
    return Response(content=twiml, media_type="application/xml")
