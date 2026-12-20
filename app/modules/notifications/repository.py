from sqlalchemy import select
from sqlalchemy.orm import Session

from app.modules.notifications.models import Notification


def get_by_id(
    db: Session,
    notification_id: int,
) -> Notification | None:
    return db.get(Notification, notification_id)

def get_by_user_id(
    db: Session,
    user_id: int,
) :
    statement = (
        select(Notification)
        .where(Notification.user_id == user_id)
    )
    return list(db.scalars(statement).all())


def get_all(
    db: Session,
    skip: int = 0,
    limit: int = 100,
) -> list[Notification]:
    statement = (
        select(Notification)
        .offset(skip)
        .limit(limit)
    )

    return list(db.scalars(statement).all())


def create(
    db: Session,
    data: dict,
) -> Notification:
    notification = Notification(**data)

    db.add(notification)
    db.flush()

    return notification


def update(
    db: Session,
    notification: Notification,
    data: dict,
) -> Notification:
    for field, value in data.items():
        setattr(notification, field, value)

    db.flush()

    return notification