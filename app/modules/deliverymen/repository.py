from sqlalchemy import select
from sqlalchemy.orm import Session

from app.modules.deliverymen.models import Deliveryman

def get_by_id(db : Session , deliveryman_id : int) -> Deliveryman | None :
    return db.get(Deliveryman,deliveryman_id)

def get_by_user_id(db : Session , user_id : int) -> Deliveryman | None :
    statement = select(Deliveryman).where(Deliveryman.user_id == user_id)
    return db.scalar(statement)

def get_by_area_id(db : Session , area_id : int , skip : int = 0 , limit : int = 100) -> list[Deliveryman]:
    statement = (
        select(Deliveryman)
        .where(Deliveryman.assigned_area_id == area_id)
        .offset(skip)
        .limit(limit)
    )
    return list(db.scalars(statement).all())

def get_all(
        db : Session ,
        skip : int = 0,
        limit : int = 100
) :
    statement = (
        select(Deliveryman)
        .offset(skip)
        .limit(limit)
    )
    return list(db.scalars(statement).all())

def create(db : Session , data):
    deliveryman = Deliveryman(**data)

    db.add(deliveryman)
    db.flush()

    return deliveryman

def update(db : Session , deliveryman : Deliveryman , data):
    for field , value in data.items():
        setattr(deliveryman , field , value)

    db.flush()

    return deliveryman