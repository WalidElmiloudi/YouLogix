from sqlalchemy.orm import Session
from fastapi import HTTPException, status

from app.modules.recipients import repository
from app.modules.recipients.models import Recipient
from app.modules.recipients.schemas import RecipientCreate, RecipientUpdate


def create_recipient(db: Session, data: RecipientCreate):
    try:
        recipient_data = data.model_dump()

        recipient = Recipient(**recipient_data)

        recipient = repository.create(db, recipient)

        db.commit()
        db.refresh(recipient)

        return recipient

    except Exception:
        db.rollback()
        raise


def get_recipient_by_id(db: Session, recipient_id: int):
    recipient = repository.get_by_id(db, recipient_id)

    if not recipient:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Recipient not found."
        )

    return recipient


def get_all_recipients(
    db: Session,
    skip: int = 0,
    limit: int = 100
):
    return repository.get_all(
        db,
        skip=skip,
        limit=limit
    )


def search_recipients(db: Session, search: str):
    return repository.search(db, search)


def update_recipient(
    db: Session,
    recipient_id: int,
    data: RecipientUpdate
):
    recipient = get_recipient_by_id(db, recipient_id)

    try:
        update_data = data.model_dump(exclude_unset=True)

        recipient = repository.update(
            db,
            recipient,
            update_data
        )

        db.commit()
        db.refresh(recipient)

        return recipient

    except Exception:
        db.rollback()
        raise