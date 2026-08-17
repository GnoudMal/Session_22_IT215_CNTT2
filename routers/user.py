from fastapi import APIRouter, Depends, HTTPException
from fastapi.security import OAuth2PasswordBearer
from sqlalchemy.orm import Session

from database import get_db
from schemas.schemas import UserResponse
from security.auth import decode_access_token
from service.user import get_user

router = APIRouter(prefix="/users", tags=["Users"])

oauth2_scheme = OAuth2PasswordBearer(tokenUrl="/auth/login")


@router.get("/me", response_model=UserResponse)
def get_me(token: str = Depends(oauth2_scheme), db: Session = Depends(get_db)):
    payload = decode_access_token(token)

    if payload is None:
        raise HTTPException(
            status_code=401, detail="Token khong hop le hoac da het han"
        )

    username = payload.get("sub")

    if not username:
        raise HTTPException(status_code=401, detail="Token khong hop le")

    user = get_user(username, db)

    if user is None:
        raise HTTPException(status_code=401, detail="Khong tim thay nguoi dung")

    return user
