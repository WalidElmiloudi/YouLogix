from fastapi.security import HTTPBearer, HTTPAuthorizationCredentials

from fastapi import Depends , HTTPException , status

from sqlalchemy.orm import Session

from app.modules.users.models import User
from app.modules.users import repository as user_repository

from app.core.config import settings
from app.core.security import decode_access_token
from app.core.database import get_db
from app.core.exceptions import credentials_exception

bearer_scheme = HTTPBearer()

def get_current_user(
        credentials : HTTPAuthorizationCredentials = Depends(bearer_scheme),
        db : Session = Depends(get_db)
) -> User :

    token = credentials.credentials

    payload = decode_access_token(token)

    if payload is None :
        raise credentials_exception

    user_id = payload.get("sub")

    if user_id is None :
        raise credentials_exception

    try :
        user_id = int(user_id)
    except(TypeError , ValueError):
        raise credentials_exception

    user = user_repository.get_by_id(db,user_id)

    if user is None :
        raise credentials_exception

    return user

def get_current_active_user(
        current_user : User = Depends(get_current_user)
) -> User :

    if not current_user.is_active:
        raise HTTPException(
            status_code = status.HTTP_403_FORBIDDEN,
            detail = "Inactive account"
        )

    return current_user

def require_roles(*allowed_roles : str):
    def role_checker(
            current_user : User = Depends(get_current_active_user),
    ) :
        if current_user.role not in allowed_roles :
            raise HTTPException(
                status_code = status.HTTP_403_FORBIDDEN,
                detail = "You do not have the permission to preform this action"
            )

        return current_user

    return role_checker