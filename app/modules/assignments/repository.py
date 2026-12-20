from datetime import datetime, timezone

from sqlalchemy import select, exists
from sqlalchemy.orm import Session

from app.modules.assignments.models import DeliveryAssignment
from app.modules.packages.models import Package


def create(db: Session, assignment: DeliveryAssignment):
    db.add(assignment)
    db.flush()
    return assignment


def get_by_id(db: Session, assignment_id: int):
    statement = select(DeliveryAssignment).where(
        DeliveryAssignment.id == assignment_id
    )
    return db.scalar(statement)


def get_by_package_id(db: Session, package_id: int):
    statement = (
        select(DeliveryAssignment)
        .where(DeliveryAssignment.package_id == package_id)
        .order_by(DeliveryAssignment.assigned_at.desc())
    )

    return list(db.scalars(statement).all())


def get_by_deliveryman_id(
    db: Session,
    deliveryman_id: int,
    skip: int = 0,
    limit: int = 100
):
    statement = (
        select(DeliveryAssignment)
        .where(DeliveryAssignment.deliveryman_id == deliveryman_id)
        .order_by(DeliveryAssignment.assigned_at.desc())
        .offset(skip)
        .limit(limit)
    )

    return list(db.scalars(statement).all())


def get_active_by_package_id(db: Session, package_id: int):
    statement = select(DeliveryAssignment).where(
        DeliveryAssignment.package_id == package_id,
        DeliveryAssignment.status == "active"
    )

    return db.scalar(statement)


def get_active_by_deliveryman_id(db: Session, deliveryman_id: int):
    statement = select(DeliveryAssignment).where(
        DeliveryAssignment.deliveryman_id == deliveryman_id,
        DeliveryAssignment.status == "active"
    )

    return list(db.scalars(statement).all())


def update(db: Session, assignment: DeliveryAssignment):
    db.flush()
    return assignment


def get_unassigned_packages(db: Session):
    active_assignment_exists = exists().where(
        DeliveryAssignment.package_id == Package.id,
        DeliveryAssignment.status == "active"
    )

    statement = (
        select(Package)
        .where(
            ~active_assignment_exists,
            Package.status.notin_(["delivered", "cancelled"])
        )
        .order_by(Package.created_at.desc())
    )

    return list(db.scalars(statement).all())