from sqlalchemy import select
from app.core.database import get_db

from app.modules.users.models import User

def get_by_email(db , email):
    statement = select(User).where(User.email == email)
    return db.scalar(statement)

def get_by_id(db , id):
    statement = select(User).where(User.id == id)
    return db.scalar(statement)

def create(db , user : User):
    db.add(user)
    db.commit()
    db.refresh(user)

    return user