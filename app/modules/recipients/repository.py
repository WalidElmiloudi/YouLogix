from sqlalchemy import select
from sqlalchemy.orm import Session

from app.modules.recipients.models import Recipient

def get_by_id(db : Session , recipient_id : int) -> Recipient | None :
    return db.get(Recipient,recipient_id)

def get_by_user_id(db : Session , user_id : int) -> Recipient | None :
    statement = select(Recipient).where(Recipient.user_id == user_id)
    return db.scalar(statement)

def get_all(db : Session , skip : int = 0 , limit : int = 100) :
    statement = (
        select(Recipient)
        .offset(skip)
        .limit(limit)
    )

    return list(db.scalars(statement).all())

def create(db : Session , data):
    recipient = Recipient(**data)

    db.add(recipient)
    db.flush()

    return recipient

def update(db : Session , recipient : Recipient , data) :
    for field , value in data.items():
        setattr(recipient , field , value)

    db.flush()

    return recipient