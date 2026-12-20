
from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from app.core.database import get_db
from app.core.dependencies import get_current_active_user
from app.shared.pagination import Limit , Skip

from app.modules.notifications import service
from app.modules.notifications.schemas import NotificationResponse

router = APIRouter(prefix="/notifications", tags=["Notifications"])


@router.get("/", response_model=list[NotificationResponse])
def get_my_notifications(
    skip: Skip = 0,
    limit: Limit = 100,
    db: Session = Depends(get_db),
    current_user=Depends(get_current_active_user),
):
    return service.get_user_notifications(
        db,
        current_user.id,
        skip,
        limit,
    )


@router.get("/unread", response_model=list[NotificationResponse])
def get_unread_notifications(
    db: Session = Depends(get_db),
    current_user=Depends(get_current_active_user),
):
    return service.get_unread_notifications(db, current_user.id)


@router.patch("/{notification_id}/read", response_model=NotificationResponse)
def mark_notification_as_read(
    notification_id: int,
    db: Session = Depends(get_db),
    current_user=Depends(get_current_active_user),
):
    return service.mark_notification_as_read(
        db,
        notification_id,
        current_user.id,
    )


@router.patch("/read-all")
def mark_all_notifications_as_read(
    db: Session = Depends(get_db),
    current_user=Depends(get_current_active_user),
):
    return service.mark_all_notifications_as_read(db, current_user.id)


@router.delete("/{notification_id}")
def delete_notification(
    notification_id: int,
    db: Session = Depends(get_db),
    current_user=Depends(get_current_active_user),
):
    return service.delete_notification(
        db,
        notification_id,
        current_user.id,
    )
