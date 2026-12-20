from fastapi import APIRouter , Depends , status
from sqlalchemy.orm import Session

from app.core.database import get_db
from app.core.dependencies import require_roles , get_current_active_user
from app.shared.pagination import Limit , Skip

from app.modules.senders import service
from app.modules.senders.models import Sender
from app.modules.users.models import User
from app.modules.senders.schemas import SenderCreate , SenderUpdate , SenderResponse


router = APIRouter(
    prefix = "/senders",
    tags = ["Senders"]
)

@router.post(
    "/",
    response_model = SenderResponse,
    status_code = status.HTTP_201_CREATED
)
def create_sender_profile(
        data : SenderCreate ,
        db : Session = Depends(get_db),
        current_user : User = Depends(get_current_active_user)
) :
    return service.create_sender(db , data , current_user)

@router.get(
    "/me",
    response_model = SenderResponse
)
def get_sender_profile(
        db : Session = Depends(get_db) ,
        current_user : User = Depends(get_current_active_user)
) :
    return service.get_my_sender_profile(db , current_user)

@router.get(
    "/",
    response_model = list[SenderResponse]
)
def get_all_senders(
        skip : Skip = 0 ,
        limit : Limit = 100 ,
        db : Session = Depends(get_db),
        current_user : User = Depends(require_roles("admin"))
) :
    return service.get_all_senders(db , skip , limit)

@router.get(
    "/{sender_id}",
    response_model = SenderResponse
)
def get_sender_by_id(
        sender_id : int ,
        db : Session = Depends(get_db),
        current_user : User = Depends(require_roles("admin"))
) :
    return service.get_sender_by_id(db , sender_id)

@router.patch(
    "/me",
    response_model = SenderResponse
)
def update_sender_profile(
        data : SenderUpdate,
        db : Session = Depends(get_db),
        current_user : User = Depends(get_current_active_user)
) :
    return service.update_my_sender_profile(db , data , current_user)