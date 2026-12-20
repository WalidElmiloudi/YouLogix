from fastapi import APIRouter , Depends , status
from sqlalchemy.orm import Session

from app.core.database import get_db
from app.core.dependencies import require_roles
from app.shared.pagination import Limit , Skip

from app.modules.users import service
from app.modules.users.models import User
from app.modules.users.schemas import UserResponse , UserUpdate

router = APIRouter(
    prefix = "/users",
    tags = ["User"]
)


@router.get(
    "/",
    response_model = list[UserResponse]
)
def get_all_users(
        skip : Skip = 0,
        limit : Limit = 100,
        db : Session = Depends(get_db),
        current_user : User = Depends(require_roles("admin"))
) :
    return service.get_all_users(
        db ,
        skip ,
        limit
    )

@router.get(
    "/{user_id}",
    response_model = UserResponse
)
def get_by_id(
        user_id : int,
        db : Session = Depends(get_db),
        current_user : User = Depends(require_roles("admin"))
) :
    return service.get_user_by_id(db , user_id)

@router.patch(
    "/{user_id}",
    response_model = UserResponse
)
def update_user(
        user_id : int ,
        data : UserUpdate,
        db : Session = Depends(get_db),
        current_user : User = Depends(require_roles("admin"))
) :
    return service.update_user(db , user_id , data)

@router.patch(
    "/{user_id}/activate",
    response_model = UserResponse
)
def activate_user(
        user_id : int,
        db : Session = Depends(get_db),
        current_user : User = Depends(require_roles("admin"))
) :
    return service.activate_user(db , user_id)

@router.patch(
    "/{user_id}/deactivate",
    response_model = UserResponse
)
def deactivate_user(
        user_id : int ,
        db : Session = Depends(get_db),
        current_user : User = Depends(require_roles("admin"))
) :
    return service.deactivate_user(db , user_id)

@router.patch(
    "/{user_id}/role",
    response_model = UserResponse
)
def change_user_role(
        user_id : int,
        role : str,
        db : Session = Depends(get_db),
        current_user : User = Depends(require_roles("admin"))
) :
    return service.change_user_role(db , user_id , role)