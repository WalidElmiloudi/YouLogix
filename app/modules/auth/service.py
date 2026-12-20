from fastapi import HTTPException , status

from app.modules.users.models import User
from app.modules.users import repository as user_repository

from app.modules.auth.schemas import (
    RegisterRequest,
    LoginRequest,
    TokenResponse
)

from app.core.security import (
    hash_password,
    verify_password,
    create_access_token
)

def register_user(data : RegisterRequest , db):
    existing_user = user_repository.get_by_email(db , str(data.email))

    if existing_user :
        raise ValueError("Email already registered !")

    hashed_password = hash_password(str(data.password))

    user = User(
        email = str(data.email),
        password_hash = hashed_password,
        role = "recipient",
    )

    try :
        user = user_repository.create(db,user)

        db.commit()
        db.refresh(user)

        return user

    except Exception :
        db.rollback()
        raise

def login_user(data : LoginRequest , db) :
    user = user_repository.get_by_email(db,str(data.email))

    if not user or not verify_password(
        data.password,
        user.password_hash
    ) :
        raise ValueError("Invalid email or password !")

    if not user.is_active :
        raise HTTPException(
            status_code = status.HTTP_403_FORBIDDEN,
            detail = "Account is inactive !"
        )

    access_token = create_access_token(
        data = {
            "sub" : str(user.id),
            "role" : user.role
        }
    )

    return TokenResponse(
        access_token = access_token,
        token_type = "bearer"
    )

