from fastapi import APIRouter , Depends , HTTPException , status
from sqlalchemy.orm import Session

from app.core.database import get_db
from app.core.dependencies import get_current_active_user
from app.modules.auth import service
from app.modules.auth.schemas import (
    RegisterRequest,
    LoginRequest,
    TokenResponse
)
from app.modules.users.schemas import UserResponse
from app.modules.users.models import User

router = APIRouter(
    prefix = "/auth",
    tags = ["Authentication"]
)

@router.post(
    "/register",
    response_model = UserResponse,
    status_code = status.HTTP_201_CREATED
)
def register(
        data : RegisterRequest,
        db : Session = Depends(get_db)
) :
    try :
        return service.register_user(data , db)

    except ValueError as exc :
        raise HTTPException(
            status_code = status.HTTP_409_CONFLICT,
            detail = str(exc)
        ) from exc


@router.post("/login" , response_model = TokenResponse)
def login(
        data: LoginRequest,
        db: Session = Depends(get_db)
):
    try:
        return service.login_user(data, db)

    except ValueError as exc:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail=str(exc)
        ) from exc

@router.get("/me")
def get_my_profile(
        current_user : User = Depends(get_current_active_user)
):
    return {
        "id" : current_user.id,
        "email" : current_user.email,
        "role" : current_user.role,
        "is_active" : current_user.is_active
    }