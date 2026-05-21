from pydantic import BaseModel, Field, EmailStr
from typing import Optional, List, Dict, Any
from datetime import datetime
from uuid import UUID


class Conditions(BaseModel):
    temperature: Optional[int]
    pressure: Optional[float]
    solvent: Optional[str]
    catalyst: Optional[str] = None
    time: Optional[int] = None
    other_params: Optional[Dict[str, Any]] = None


class ReactionPredictionRequest(BaseModel):
    smiles: str
    conditions: Conditions
    user_id: Optional[str] = None
    use_rag: bool = True


class Credibility(BaseModel):
    is_valid: bool
    reason: Optional[str]
    cross_ref_found: bool = False


class Safety(BaseModel):
    hazard_warnings: List[str] = []
    toxicity_level: str = "low"
    blocked: bool = False


class ReactionPredictionResponse(BaseModel):
    id: UUID
    input_smiles: str
    predicted_product_smiles: str
    predicted_yield: float
    confidence_score: float
    credibility: Credibility
    safety: Safety
    mechanism: Optional[str]
    yield_notes: Optional[str]
    safety_notes: Optional[str]
    rag_context: Optional[str]
    created_at: datetime
    status: str


class Token(BaseModel):
    access_token: str
    token_type: str = "bearer"


class LoginRequest(BaseModel):
    email: EmailStr
    password: str


class FeedbackRequest(BaseModel):
    reaction_id: UUID
    feedback_text: str
    rating: int = Field(..., ge=1, le=5)
