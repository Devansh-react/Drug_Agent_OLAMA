from sqlalchemy.orm import Session
from app.models.database import ReactionHistory, User
from datetime import datetime
import uuid
from typing import List


def save_reaction(db: Session, user_id, input_smiles: str, conditions: dict, predicted_smiles: str, predicted_yield: float, confidence: float, mechanism: str, status: str = "success"):
    rh = ReactionHistory(
        user_id=user_id,
        input_smiles=input_smiles,
        conditions=conditions,
        predicted_smiles=predicted_smiles,
        predicted_yield=predicted_yield,
        confidence_score=confidence,
        mechanism=mechanism,
        status=status,
    )
    db.add(rh)
    db.commit()
    db.refresh(rh)
    return rh.id


def get_history(db: Session, user_id=None, limit: int = 50) -> List[ReactionHistory]:
    q = db.query(ReactionHistory).order_by(ReactionHistory.created_at.desc()).limit(limit)
    if user_id:
        q = q.filter(ReactionHistory.user_id == user_id)
    return q.all()


def create_user(db: Session, email: str, hashed_password: str):
    u = User(email=email, hashed_password=hashed_password)
    db.add(u)
    db.commit()
    db.refresh(u)
    return u
