from sqlalchemy import select
from sqlalchemy.orm import Session

from app.modules.history.models import HistoryStatus

def get_by_id(db : Session , history_id) -> HistoryStatus | None :
    return db.get(HistoryStatus,history_id)

def get_by_package_id(db : Session , package_id : int):
    statement = (
        select(HistoryStatus)
        .where(HistoryStatus.package_id == package_id)
        .order_by(HistoryStatus.changed_at.desc())
    )

    return list(db.scalars(statement).all())

def create(db : Session , data):
    history = HistoryStatus(**data)

    db.add(history)
    db.flush()

    return history