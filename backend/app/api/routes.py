from fastapi import APIRouter, Depends, UploadFile, File, HTTPException
from app.models import schemas
from app.api.dependencies import get_current_user
from app.agents import supervisor_agent
from app.database.connection import SessionLocal

router = APIRouter()


@router.post("/auth/login", response_model=schemas.Token)
def login(req: schemas.LoginRequest):
    # Dummy implementation: accept any credentials and return fixed token
    from app.core.auth import create_access_token

    token = create_access_token(req.email)
    return {"access_token": token, "token_type": "bearer"}


@router.post("/predict", response_model=dict)
def predict(req: schemas.ReactionPredictionRequest, user=Depends(get_current_user)):
    db = SessionLocal()
    try:
        req.user_id = user.get("user_id")
        resp = supervisor_agent.run_prediction(db, req)
        return resp
    finally:
        db.close()


@router.post("/chat")
def chat(message: dict):
    # Dummy chat: echo
    return {"response": f"Echo: {message.get('message')}"}


@router.get("/history")
def history(user=Depends(get_current_user)):
    db = SessionLocal()
    try:
        from app.database import crud

        items = crud.get_history(db, user_id=user.get("user_id"))
        return items
    finally:
        db.close()


@router.post("/feedback")
def feedback(req: schemas.FeedbackRequest, user=Depends(get_current_user)):
    # Dummy: accept feedback
    return {"success": True}


@router.post("/upload-model")
def upload_model(file: UploadFile = File(...), user=Depends(get_current_user)):
    # Admin-only check omitted — accept and return dummy model id
    return {"model_id": "model_dummy_001", "status": "uploaded"}
