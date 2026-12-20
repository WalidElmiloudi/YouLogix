from sqlalchemy.orm import Session

from app.modules.history import repository
from app.modules.history.schemas import HistoryStatusCreate

from fastapi import HTTPException, status


def create_history_record(
        db: Session,
        data: HistoryStatusCreate,
):
    history_data = data.model_dump()

    try:
        history = repository.create(db, history_data)

        db.commit()

        db.refresh(history)

        return history

    except Exception:
        db.rollback()
        raise

def get_history_by_id(
        db: Session,
        history_id: int
):
    history = repository.get_by_id(db, history_id)

    if not history:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="History not found"
        )

    return history

def get_package_history(
        db: Session,
        package_id : int
):
    return repository.get_by_package_id(db, package_id)
