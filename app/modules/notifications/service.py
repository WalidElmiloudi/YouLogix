from sqlalchemy.orm import Session

from app.modules.notifications import repository

from fastapi import HTTPException, status

def create_notification(
        db : Session,
        data
) :
    try :
        notification = repository.create(db , data)

        db.commit()
        db.refresh(notification)

        return notification
    except Exception :
        db.rollback()
        raise

def get_notification_by_id(
        db: Session,
        notification_id: int
):
    notification = repository.get_by_id(db, notification_id)

    if not notification:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Notification not found"
        )

    return notification

def get_user_notifications(
        db: Session,
        user_id : int
):
    return repository.get_by_user_id(db, user_id)

def get_deliveryman_assignments(
        db: Session,
        deliveryman_id : int
):
    return repository.get_by_deliveryman_id(db, deliveryman_id)

def mark_notification_as_read(
        db :  Session ,
        data,
        notification_id : int
) :
    notification = get_notification_by_id(db , notification_id)

    try :
        notification = repository.update(db , notification , data)

        db.commit()
        db.refresh(notification)

        return notification
    except Exception :
        db.rollback()
        raise

