from sqlalchemy import select
from sqlalchemy.orm import Session

from app.modules.areas.models import Area


def get_by_id(db: Session, area_id: int) -> Area | None:
    return db.get(Area, area_id)

def get_active(
        db: Session,
        skip: int = 0,
        limit: int = 100
):
    statement = (
        select(Area)
        .where(Area.is_active.is_(True))
        .offset(skip)
        .limit(limit)
    )
    return list(db.scalars(statement).all())


def get_all(
        db: Session,
        skip: int = 0,
        limit: int = 100
):
    statement = (
        select(Area)
        .offset(skip)
        .limit(limit)
    )
    return list(db.scalars(statement).all())


def create(db: Session, data):
    area = Area(**data)

    db.add(area)
    db.flush()

    return area


def update(db: Session, area: Area, data):
    for field, value in data.items():
        setattr(area, field, value)

    db.flush()

    return area