from sqlalchemy import select
from sqlalchemy.orm import Session

from app.modules.users.models import User


def get_by_email(db: Session, email: str):
    statement = select(User).where(User.email == email)
    return db.scalar(statement)


def get_by_id(db: Session, user_id: int):
    return db.get(User, user_id)


def get_all(db: Session, skip: int = 0, limit: int = 100):
    statement = (
        select(User)
        .order_by(User.id)
        .offset(skip)
        .limit(limit)
    )
    return list(db.scalars(statement).all())


def create(db: Session, user: User):
    db.add(user)
    db.flush()
    return user


def update(db: Session, user: User, data: dict):
    for field, value in data.items():
        setattr(user, field, value)

    db.flush()
    return user


def activate(db: Session, user: User):
    user.is_active = True
    db.flush()
    return user


def deactivate(db: Session, user: User):
    user.is_active = False
    db.flush()
    return user


def change_role(db: Session, user: User, role: str):
    user.role = role
    db.flush()
    return user
