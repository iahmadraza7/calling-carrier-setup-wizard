from fastapi import APIRouter
from datetime import datetime
from app.config import settings

router = APIRouter()

@router.get("/health")
async def health_check():
    """Health check endpoint"""
    return {
        "ok": True,
        "storage_path": settings.STORAGE_PATH,
        "time": datetime.utcnow().isoformat()
    }
