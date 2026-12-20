from sqlalchemy.orm import Session
from fastapi import HTTPException, status

from app.modules.recipients import repository
from app.modules.recipients.schemas import RecipientCreate, RecipientUpdate
from app.modules.users import repository as user_repository


def create_recipient(db: Session, data: RecipientCreate):
    if not user_repository.get_by_id(db, data.user_id):
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="User not found."
        )

    if repository.get_by_user_id(db, data.user_id):
        raise HTTPException(
            status_code=status.HTTP_409_CONFLICT,
            detail="This user already has a recipient profile."
        )

    try:
        recipient_data = data.model_dump()

        recipient = repository.create(db, recipient_data)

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
        update_data = data.model_dump(exclude_unset=True, exclude_none=True)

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