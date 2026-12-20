from sqlalchemy import select , update , func
from datetime import datetime, timezone
from sqlalchemy.orm import Session

from app.modules.notifications.models import Notification


def create(db: Session, notification: Notification):
    db.add(notification)
    db.flush()
    return notification


def get_by_id(db: Session, notification_id: int):
    statement = select(Notification).where(
        Notification.id == notification_id
    )
    return db.scalar(statement)


def get_all_by_user(
    db: Session,
    user_id: int,
    skip: int = 0,
    limit: int = 100
):
    statement = (
        select(Notification)
        .where(Notification.user_id == user_id)
        .order_by(Notification.created_at.desc())
        .offset(skip)
        .limit(limit)
    )

    return list(db.scalars(statement).all())


def get_unread_by_user(db: Session, user_id: int):
    statement = (
        select(Notification)
        .where(
            Notification.user_id == user_id,
            Notification.is_read.is_(False)
        )
        .order_by(Notification.created_at.desc())
    )

    return list(db.scalars(statement).all())


def get_unread_count(db: Session, user_id: int):
    statement = (
        select(func.count(Notification.id))
        .where(
            Notification.user_id == user_id,
            Notification.is_read.is_(False)
        )
    )

    return db.scalar(statement)


def mark_as_read(db: Session, notification: Notification):

    notification.is_read = True
    notification.read_at = datetime.now(timezone.utc)

    db.flush()
    return notification


def mark_all_as_read(db: Session, user_id: int):
    statement = (
        update(Notification)
        .where(
            Notification.user_id == user_id,
            Notification.is_read.is_(False)
        )
        .values(
            is_read=True,
            read_at=datetime.now(timezone.utc)
        )
    )

    result = db.execute(statement)
    return result.rowcount


def delete(db: Session, notification: Notification):
    db.delete(notification)
    db.flush()