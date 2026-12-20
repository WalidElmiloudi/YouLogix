from datetime import datetime, timezone
from uuid import uuid4

from fastapi import HTTPException, status
from sqlalchemy.orm import Session

from app.modules.packages import repository
from app.modules.packages.schemas import PackageCreate, PackageUpdate

from app.modules.senders import repository as sender_repository
from app.modules.recipients import repository as recipient_repository
from app.modules.areas import repository as area_repository

from app.modules.history import repository as history_repository


def create_package(db: Session, data: PackageCreate, current_user):
    sender = sender_repository.get_by_user_id(db, current_user.id)

    if not sender:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Sender profile not found."
        )

    recipient = recipient_repository.get_by_id(db, data.recipient_id)

    if not recipient:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Recipient not found."
        )

    area = area_repository.get_by_id(db, data.area_id)

    if not area or not area.is_active:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Invalid or inactive delivery area."
        )

    try:
        package_data = data.model_dump()

        package_data["sender_id"] = sender.id
        package_data["tracking_number"] = f"YEX-{uuid4().hex[:12].upper()}"
        package_data["status"] = "created"

        package = repository.create(db, package_data)

        history_data = {
            "package_id": package.id,
            "old_status": None,
            "new_status": "created",
            "changed_by_user_id": current_user.id,
            "note": "Package created."
        }

        history_repository.create(db, history_data)

        db.commit()
        db.refresh(package)

        return package

    except Exception:
        db.rollback()
        raise


def get_package_by_id(db: Session, package_id: int, current_user):
    package = repository.get_by_id(db, package_id)

    if not package:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Package not found."
        )

    # Senders can only access their own packages.
    if current_user.role == "sender":
        sender = sender_repository.get_by_user_id(db, current_user.id)

        if not sender or package.sender_id != sender.id:
            raise HTTPException(
                status_code=status.HTTP_403_FORBIDDEN,
                detail="You cannot access this package."
            )

    # Recipients can only access packages sent to them.
    if current_user.role == "recipient":
        recipient = recipient_repository.get_by_user_id(db, current_user.id)

        if not recipient or package.recipient_id != recipient.id:
            raise HTTPException(
                status_code=status.HTTP_403_FORBIDDEN,
                detail="You cannot access this package."
            )

    # Deliverymen can only access packages assigned to them.
    if current_user.role == "deliveryman":
        from app.modules.deliverymen import repository as deliveryman_repository
        from app.modules.assignments import repository as assignment_repository

        deliveryman = deliveryman_repository.get_by_user_id(
            db, current_user.id
        )

        if not deliveryman:
            raise HTTPException(
                status_code=status.HTTP_403_FORBIDDEN,
                detail="Deliveryman profile not found."
            )

        assignment = assignment_repository.get_active_by_package_id(
            db, package_id
        )

        if not assignment or assignment.deliveryman_id != deliveryman.id:
            raise HTTPException(
                status_code=status.HTTP_403_FORBIDDEN,
                detail="This package is not assigned to you."
            )

    return package


def get_package_by_tracking_number(db: Session, tracking_number: str):
    package = repository.get_by_tracking_number(db, tracking_number)

    if not package:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Package not found."
        )

    return package


def get_all_packages(db: Session, skip: int = 0, limit: int = 100):
    return repository.get_all(db, skip, limit)


def get_packages_by_sender(db: Session, user_id: int):
    sender = sender_repository.get_by_user_id(db, user_id)

    if not sender:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Sender profile not found."
        )

    return repository.get_by_sender_id(db, sender.id)


def get_packages_by_recipient(db: Session, recipient_id: int):
    recipient = recipient_repository.get_by_id(db, recipient_id)

    if not recipient:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Recipient not found."
        )

    return repository.get_by_recipient_id(db, recipient_id)


def get_packages_by_area(db: Session, area_id: int):
    return repository.get_by_area_id(db, area_id)


def get_packages_by_status(db: Session, package_status: str):
    return repository.get_by_status(db, package_status)


def update_package(
    db: Session,
    package_id: int,
    data: PackageUpdate,
    current_user
):
    package = get_package_by_id(db, package_id, current_user)

    if package.status in ["delivered", "cancelled"]:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Cannot update a delivered or cancelled package."
        )

    # Senders should not modify operational fields.
    if current_user.role == "sender":
        allowed_fields = {"description", "weight", "destination_address", "destination_city"}

        update_data = {
            key: value
            for key, value in data.model_dump(exclude_unset=True, exclude_none=True).items()
            if key in allowed_fields
        }
    else:
        update_data = data.model_dump(exclude_unset=True, exclude_none=True)

    try:
        package = repository.update(db, package, update_data)

        db.commit()
        db.refresh(package)

        return package

    except Exception:
        db.rollback()
        raise


def update_package_status(
    db: Session,
    package_id: int,
    data,
    current_user
):
    package = get_package_by_id(db, package_id, current_user)

    old_status = package.status
    new_status = data.new_status

    allowed_transitions = {
        "created": ["collected", "cancelled"],
        "collected": ["in_stock", "cancelled"],
        "in_stock": ["in_transit", "cancelled"],
        "in_transit": ["delivered"],
        "delivered": [],
        "cancelled": [],
    }

    if new_status not in allowed_transitions.get(old_status, []):
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail=f"Cannot change package status from {old_status} to {new_status}."
        )

    # Only deliverymen can update operational statuses.
    if current_user.role == "deliveryman" and new_status not in [
        "collected", "delivered"
    ]:
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="You cannot perform this status transition."
        )

    try:
        package.status = new_status
        package.updated_at = datetime.now(timezone.utc)

        history_data = {
            "package_id": package.id,
            "old_status": old_status,
            "new_status": new_status,
            "changed_by_user_id": current_user.id,
            "note": data.note
        }

        history_repository.create(db, history_data)

        db.commit()
        db.refresh(package)

        return package

    except Exception:
        db.rollback()
        raise


def cancel_package(db: Session, package_id: int, current_user):
    package = get_package_by_id(db, package_id, current_user)

    if package.status in ["delivered", "cancelled", "in_transit"]:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="This package cannot be cancelled."
        )

    try:
        old_status = package.status
        package.status = "cancelled"
        package.updated_at = datetime.now(timezone.utc)

        history_data = {
            "package_id": package.id,
            "old_status": old_status,
            "new_status": "cancelled",
            "changed_by_user_id": current_user.id,
            "note": "Package cancelled."
        }

        history_repository.create(db, history_data)

        db.commit()
        db.refresh(package)

        return package

    except Exception:
        db.rollback()
        raise