from fastapi import HTTPException, status

from models.user import UserModel
from schemas.schemas import LoginRequest, RegisterRequest, TokenResponse, UserResponse
from sqlalchemy.orm import Session

from security.auth import generate_access_token
from security.password import hash_password, verify_password


def RegisterUser(request: RegisterRequest, db: Session):
    username_exists = (
        db.query(UserModel).filter(request.username == UserModel.username).first()
    )

    if username_exists:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST, detail="Tài khoản đã tồn tại"
        )

    new_user = UserModel(
        username=request.username, hash_password=hash_password(request.password)
    )

    db.add(new_user)
    db.commit()
    db.refresh(new_user)

    return UserResponse(username=new_user.username)


def LoginUser(username: str, password: str, db: Session):
    user = db.query(UserModel).filter(UserModel.username == username).first()

    if not user:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Tài khoản hoặc mật khẩu không đúng",
        )

    if not verify_password(password, user.hash_password):
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Tài khoản hoặc mật khẩu không đúng",
        )

    token = generate_access_token(username)

    return {"access_token": token, "token_type": "bearer"}


def get_user(username: str, db: Session):
    user = db.query(UserModel).filter(UserModel.username == username).first()
    return user
