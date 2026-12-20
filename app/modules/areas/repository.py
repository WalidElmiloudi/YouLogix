from sqlalchemy import select
from sqlalchemy.orm import Session

from app.modules.areas.models import Area


def create(db: Session, area: Area):
    db.add(area)
    db.flush()
    return area


def get_by_id(db: Session, area_id: int):
    statement = select(Area).where(
        Area.id == area_id
    )
    return db.scalar(statement)


def get_by_postal_code(db: Session, postal_code: str):
    statement = select(Area).where(
        Area.postal_code == postal_code
    )
    return db.scalar(statement)


def get_all(
    db: Session,
    skip: int = 0,
    limit: int = 100
):
    statement = (
        select(Area)
        .order_by(Area.id)
        .offset(skip)
        .limit(limit)
    )

    return list(db.scalars(statement).all())


def get_active_areas(db: Session):
    statement = (
        select(Area)
        .where(Area.is_active.is_(True))
        .order_by(Area.name)
    )

    return list(db.scalars(statement).all())


def update(db: Session, area: Area, data: dict):
    for field, value in data.items():
        setattr(area, field, value)

    db.flush()
    return area


def activate(db: Session, area: Area):
    area.is_active = True

    db.flush()
    return area


def deactivate(db: Session, area: Area):
    area.is_active = False

    db.flush()
    return area