
from sqlalchemy.orm import Session
from fastapi import HTTPException, status

from app.modules.users import repository
from app.modules.users.models import User
from app.modules.users.schemas import UserUpdate


def get_user_by_id(db: Session, user_id: int):
    user = repository.get_by_id(db, user_id)

    if not user:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="User not found."
        )

    return user


def get_user_by_email(db: Session, email: str):
    user = repository.get_by_email(db, email)

    if not user:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="User not found."
        )

    return user


def get_all_users(
    db: Session,
    skip: int = 0,
    limit: int = 100
):
    return repository.get_all(db, skip, limit)


def update_user(
    db: Session,
    user_id: int,
    data: UserUpdate
):
    user = get_user_by_id(db, user_id)

    update_data = data.model_dump(exclude_unset=True)

    update_data.pop("password_hash", None)
    update_data.pop("role", None)
    update_data.pop("is_active", None)

    new_email = update_data.get("email")

    if new_email and new_email != user.email:
        existing_user = repository.get_by_email(db, new_email)

        if existing_user:
            raise HTTPException(
                status_code=status.HTTP_409_CONFLICT,
                detail="Email already registered."
            )

    try:
        user = repository.update(db, user, update_data)
        db.commit()
        db.refresh(user)

        return user

    except Exception:
        db.rollback()
        raise


def activate_user(db: Session, user_id: int):
    user = get_user_by_id(db, user_id)

    try:
        user = repository.activate(db, user)
        db.commit()
        db.refresh(user)

        return user

    except Exception:
        db.rollback()
        raise


def deactivate_user(db: Session, user_id: int):
    user = get_user_by_id(db, user_id)

    try:
        user = repository.deactivate(db, user)
        db.commit()
        db.refresh(user)

        return user

    except Exception:
        db.rollback()
        raise


def change_user_role(
    db: Session,
    user_id: int,
    role: str
):
    user = get_user_by_id(db, user_id)

    allowed_roles = [
        "admin",
        "manager",
        "sender",
        "recipient",
        "deliveryman"
    ]

    if role not in allowed_roles:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Invalid user role."
        )

    try:
        user = repository.change_role(db, user, role)
        db.commit()
        db.refresh(user)

        return user

    except Exception:
        db.rollback()
        raise
