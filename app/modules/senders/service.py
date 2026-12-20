from sqlalchemy.orm import Session

from  app.modules.senders import repository
from app.modules.senders.schemas import SenderCreate , SenderUpdate
from  app.modules.senders.models import Sender
from app.modules.users.models import User

from fastapi import HTTPException , status

def create_sender(
        db : Session,
        data : SenderCreate,
        current_user : User
) :
    existing_sender = repository.get_by_user_id(
        db ,
        current_user.id
    )

    if existing_sender :
        raise HTTPException(
            status_code = status.HTTP_409_CONFLICT,
            detail = "This user already has a sender profile !"
        )

    sender_data = data.model_dump()

    sender_data["user_id"] = current_user.id

    try :
        sender = repository.create(db , sender_data)

        db.commit()

        db.refresh(sender)

        return sender
    except Exception :
        db.rollback()
        raise

def get_sender_by_id(
        db : Session ,
        sender_id : int
) :
    sender = repository.get_by_id(db , sender_id)

    if not sender :
        raise HTTPException(
            status_code = status.HTTP_404_NOT_FOUND,
            detail = "Sender not found !"
        )

    return sender

def get_my_sender_profile(
        db : Session,
        current_user : User
) :
    sender = repository.get_by_user_id(
        db ,
        current_user.id
    )

    if not sender :
        raise HTTPException(
            status_code = status.HTTP_404_NOT_FOUND,
            detail = "sender profile not found"

        )


    return sender

def get_all_senders(
    db: Session,
    skip: int = 0,
    limit: int = 100,
) :

    return repository.get_all(
        db,
        skip=skip,
        limit=limit,
    )

def update_my_sender_profile(
    db: Session,
    data: SenderUpdate,
    current_user: User,
) -> Sender:

    sender = repository.get_by_user_id(
        db,
        current_user.id,
    )

    if not sender:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Sender profile not found.",
        )

    update_data = data.model_dump(exclude_unset=True, exclude_none=True)

    try:
        sender = repository.update(
            db,
            sender,
            update_data,
        )

        db.commit()
        db.refresh(sender)

        return sender

    except Exception:
        db.rollback()
        raise