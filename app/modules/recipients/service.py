from sqlalchemy.orm import Session

from  app.modules.recipients import repository
from app.modules.recipients.schemas import RecipientCreate , RecipientUpdate
from  app.modules.recipients.models import Recipient
from app.modules.users.models import User

from fastapi import HTTPException , status

def create_recipient(
        db : Session,
        data : RecipientCreate ,
        current_user : User
) :
    existing_recipient = repository.get_by_user_id(
        db ,
        current_user.id
    )

    if existing_recipient :
        raise HTTPException(
            status_code = status.HTTP_409_CONFLICT,
            detail = "This user already has a recipient profile !"
        )

    recipient_data = data.model_dump()

    recipient_data["user_id"] = current_user.id

    try :
        sender = repository.create(db , recipient_data)

        db.commit()

        db.refresh(sender)

        return sender
    except Exception :
        db.rollback()
        raise

def get_recipient_by_id(
        db : Session ,
        recipient_id : int
) :
    recipient = repository.get_by_id(db , recipient_id)

    if not recipient :
        raise HTTPException(
            status_code = status.HTTP_404_NOT_FOUND,
            detail = "Recipient not found !"
        )

    return recipient

def get_my_recipient_profile(
        db : Session,
        current_user : User
) :
    recipient = repository.get_by_user_id(
        db ,
        current_user.id
    )

    if not recipient :
        raise HTTPException(
            status_code = status.HTTP_404_NOT_FOUND,
            detail = "Recipient profile not found"

        )


    return recipient

def get_all_recipients(
    db: Session,
    skip: int = 0,
    limit: int = 100,
) :

    return repository.get_all(
        db,
        skip=skip,
        limit=limit,
    )

def update_my_recipient_profile(
    db: Session,
    data: RecipientUpdate,
    current_user: User,
) -> Recipient:

    recipient = repository.get_by_user_id(
        db,
        current_user.id,
    )

    if not recipient:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Recipient profile not found.",
        )

    update_data = data.model_dump(exclude_unset=True)

    try:
        recipient = repository.update(
            db,
            recipient,
            update_data,
        )

        db.commit()
        db.refresh(recipient)

        return recipient

    except Exception:
        db.rollback()
        raise