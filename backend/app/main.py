from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from app.config import settings
from app.routes import health, providers, webhooks, twilio_voice, signalwire_voice

# Create FastAPI app
app = FastAPI(
    title=settings.API_TITLE,
    version=settings.API_VERSION,
    description="Multi-carrier setup wizard API for configuring inbound voice webhooks"
)

# CORS middleware
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Include routers
app.include_router(health.router, tags=["Health"])
app.include_router(providers.router, tags=["Providers"])
app.include_router(webhooks.router, tags=["Webhooks"])
app.include_router(twilio_voice.router, tags=["Twilio Voice"])
app.include_router(signalwire_voice.router, tags=["SignalWire Voice"])

@app.get("/")
async def root():
    """Root endpoint"""
    return {
        "message": "Carrier Setup Wizard API",
        "version": settings.API_VERSION,
        "docs": "/docs"
    }

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)
