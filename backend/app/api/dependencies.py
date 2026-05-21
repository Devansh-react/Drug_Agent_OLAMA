from fastapi import Depends, HTTPException
from fastapi.security import HTTPBearer, HTTPAuthorizationCredentials
from app.core.auth import decode_access_token

security = HTTPBearer()


def get_current_user(credentials: HTTPAuthorizationCredentials = Depends(security)):
    token = credentials.credentials
    data = decode_access_token(token)
    if not data:
        raise HTTPException(status_code=401, detail="Invalid authentication credentials")
    user_id = data.get("sub")
    return {"user_id": user_id}
