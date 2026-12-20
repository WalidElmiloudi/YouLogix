from sqlalchemy import select
from sqlalchemy.orm import Session

from app.modules.senders.models import Sender

def get_by_id(db : Session, sender_id : int) -> Sender | None :
    return db.get(Sender,sender_id)

def get_by_user_id(db : Session , user_id : int) -> Sender | None :
    statement = select(Sender).where(Sender.user_id == user_id)
    return db.scalar(statement)

def get_all(
        db : Session,
        skip : int = 0,
        limit : int = 100
):
    statement = (
        select(Sender)
        .offset(skip)
        .limit(limit)
    )
    return list(db.scalars(statement).all())

def create(db : Session , data):
    sender = Sender(**data)

    db.add(sender)
    db.flush()

    return sender

def update(db : Session , sender : Sender , data):
    for field , value in data.items():
        setattr(sender , field , value)

    db.flush()

    return sender
