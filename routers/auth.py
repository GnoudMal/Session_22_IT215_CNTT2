from fastapi import APIRouter, Depends, Form, HTTPException
from fastapi.security import OAuth2PasswordBearer

from database import get_db
from schemas.schemas import LoginRequest, RegisterRequest, TokenResponse, UserResponse
from sqlalchemy.orm import Session

from security.auth import decode_access_token
from service.user import LoginUser, RegisterUser, get_user

router = APIRouter(prefix="/auth", tags=["authentication"])


@router.post("/register", response_model=UserResponse)
def register(schema: RegisterRequest, db: Session = Depends(get_db)):
    return RegisterUser(request=schema, db=db)


@router.post("/login", response_model=TokenResponse)
def login(
    username: str = Form(...), password: str = Form(...), db: Session = Depends(get_db)
):
    return LoginUser(username=username, password=password, db=db)
