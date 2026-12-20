from datetime import datetime, timezone

from fastapi import HTTPException, status
from sqlalchemy.orm import Session

from app.modules.notifications import repository
from app.modules.notifications.models import Notification


def create_notification(
    db: Session,
    user_id: int,
    title: str,
    message: str,
    notification_type: str,
    package_id: int | None = None
):
    try:
        notification = Notification(
            user_id=user_id,
            package_id=package_id,
            title=title,
            message=message,
            type=notification_type
        )

        notification = repository.create(db, notification)

        db.commit()
        db.refresh(notification)

        return notification

    except Exception:
        db.rollback()
        raise


def get_notification_by_id(
    db: Session,
    notification_id: int,
    current_user
):
    notification = repository.get_by_id(db, notification_id)

    if not notification:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Notification not found."
        )

    if notification.user_id != current_user.id:
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="You cannot access this notification."
        )

    return notification


def get_user_notifications(
    db: Session,
    user_id: int,
    skip: int = 0,
    limit: int = 100
):
    return repository.get_all_by_user(
        db,
        user_id,
        skip,
        limit
    )


def get_unread_notifications(db: Session, user_id: int):
    return repository.get_unread_by_user(db, user_id)


def get_unread_count(db: Session, user_id: int):
    return repository.get_unread_count(db, user_id)


def mark_notification_as_read(
    db: Session,
    notification_id: int,
    user_id: int
):
    notification = repository.get_by_id(db, notification_id)

    if not notification:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Notification not found."
        )

    if notification.user_id != user_id:
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="You cannot modify this notification."
        )

    if notification.is_read:
        return notification

    try:
        notification = repository.mark_as_read(db, notification)

        db.commit()
        db.refresh(notification)

        return notification

    except Exception:
        db.rollback()
        raise


def mark_all_notifications_as_read(db: Session, user_id: int):
    try:
        updated_count = repository.mark_all_as_read(db, user_id)

        db.commit()

        return {
            "message": "All notifications marked as read.",
            "updated_count": updated_count
        }

    except Exception:
        db.rollback()
        raise


def delete_notification(
    db: Session,
    notification_id: int,
    user_id: int
):
    notification = repository.get_by_id(db, notification_id)

    if not notification:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Notification not found."
        )

    if notification.user_id != user_id:
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="You cannot delete this notification."
        )

    try:
        repository.delete(db, notification)

        db.commit()

        return {"message": "Notification deleted successfully."}

    except Exception:
        db.rollback()
        raise