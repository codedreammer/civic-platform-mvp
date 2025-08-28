import uuid
import random
import re
from fastapi import APIRouter, HTTPException
from pydantic import BaseModel, Field


router = APIRouter()

# ---------- Schemas ----------
# amazonq-ignore-next-line
class FingerprintLoginRequest(BaseModel):
    fingerprint: str = Field(
        min_length=10, 
        max_length=128, 
        description="Device/browser fingerprint hash"
    )

class AuthResponse(BaseModel):
    user_id: str
    session_token: str


# ---------- Endpoints ----------
@router.post("/login", response_model=AuthResponse, tags=["Authentication"])
async def fingerprint_login(payload: FingerprintLoginRequest):
    """
    Simulates fingerprint-based login with enhanced validation.
    Generates a random UUID as user_id and a secure session token.
    """
    try:
        # Enhanced fingerprint validation
        if not payload.fingerprint or not payload.fingerprint.strip():
            raise HTTPException(status_code=400, detail="Fingerprint required")
        
        # Basic format validation (alphanumeric + some special chars)
        if not re.match(r'^[a-zA-Z0-9_-]+$', payload.fingerprint):
            raise HTTPException(status_code=400, detail="Invalid fingerprint format")

        user_id = str(uuid.uuid4())  # unique user ID
        session_token = f"session_{uuid.uuid4().hex[:16]}_{random.randint(1000, 9999)}"

        return AuthResponse(user_id=user_id, session_token=session_token)
    
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(status_code=500, detail="Authentication service error")


@router.get("/status", tags=["Authentication"])
async def auth_status():
    """
    Simple check to confirm Auth API is working.
    """
    return {"message": "Auth service is live ✅"}
