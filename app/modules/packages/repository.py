from sqlalchemy import select
from sqlalchemy.orm import Session

from app.modules.packages.models import Package


def get_by_id(db: Session, package_id: int) -> Package | None:
    return db.get(Package, package_id)

def get_by_tracking_number(db : Session , tracking_number : str) ->Package | None :
    statement = select(Package).where(Package.tracking_number == tracking_number)
    return db.scalar(statement)

def get_by_sender_id(
        db : Session,
        sender_id : int,
        skip : int = 0,
        limit : int = 100
) :
    statement = (
        select(Package)
        .where(Package.sender_id == sender_id)
        .offset(skip)
        .limit(limit)
    )

    return list(db.scalars(statement).all())

def get_by_recipient_id(
        db : Session,
        recipient_id : int,
        skip : int = 0,
        limit : int = 100
) :
    statement = (
        select(Package)
        .where(Package.recipient_id == recipient_id)
        .offset(skip)
        .limit(limit)
    )

    return list(db.scalars(statement).all())

def get_by_area_id(
        db : Session,
        area_id : int,
        skip : int = 0,
        limit : int = 100
) :
    statement = (
        select(Package)
        .where(Package.area_id == area_id)
        .offset(skip)
        .limit(limit)
    )

    return list(db.scalars(statement).all())

def get_by_status(
        db : Session,
        status : str,
        skip : int = 0,
        limit : int = 100
) :
    statement = (
        select(Package)
        .where(Package.status== status)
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
        select(Package)
        .offset(skip)
        .limit(limit)
    )
    return list(db.scalars(statement).all())


def create(db: Session, data):
    package = Package(**data)

    db.add(package)
    db.flush()

    return package


def update(db: Session, package: Package, data):
    for field, value in data.items():
        setattr(package, field, value)

    db.flush()

    return package