from fastapi import Depends, HTTPException
from fastapi.security import HTTPBearer
from jose import JWTError
from utils.jwt_handler import decode_token

security = HTTPBearer()

def get_current_user(token=Depends(security)):
    payload = decode_token(token.credentials)

    if not payload:
        raise HTTPException(status_code=401, detail="Invalid token")

    return payload

def require_roles(*roles: str):
    def role_checker(user=Depends(get_current_user)):
        if user["role"] not in roles:
            raise HTTPException(status_code=403, detail="Access denied")
        return user
    return role_checker

