from fastapi import APIRouter
from pydantic import BaseModel, Field, HttpUrl
from datetime import datetime
import sys
import os

# Adhering to the project structure, we import the skill logic
# Note: In a production app, skills might be managed differently.
# Here we implement the logic from .antigravity/skills/compliance_tools.py directly
def calculate_risk(confidence: float, is_structural: bool) -> float:
    if is_structural:
        return 1.0
    return 1.0 - confidence

router = APIRouter()

class ComplianceRequest(BaseModel):
    # Realtor License ID Rule: Must be exactly 8 characters long
    realtor_license_id: str = Field(..., min_length=8, max_length=8)
    image_url: HttpUrl
    is_structural_change: bool
    ai_confidence_score: float = Field(..., ge=0.0, le=1.0)

@router.post("/verify-image")
async def verify_image(request: ComplianceRequest):
    risk_rating = calculate_risk(
        confidence=request.ai_confidence_score,
        is_structural=request.is_structural_change
    )
    
    return {
        "realtor_license_id": request.realtor_license_id,
        "risk_rating": risk_rating,
        "timestamp": datetime.now().isoformat()
    }
