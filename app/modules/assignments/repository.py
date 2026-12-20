from sqlalchemy import select
from sqlalchemy.orm import Session

from app.modules.assignments.models import DeliveryAssignment

def get_by_id(db : Session , assignment_id : int) -> DeliveryAssignment | None :
    return db.get(DeliveryAssignment , assignment_id)

def get_by_package_id(
        db : Session,
        package_id : int,
) :
    statement = (
        select(DeliveryAssignment)
        .where(DeliveryAssignment.package_id == package_id)
        .order_by(DeliveryAssignment.assigned_at.desc())
    )

    return list(db.scalars(statement).all())

def get_by_deliveryman_id(
        db : Session,
        deliveryman_id : int
) :
    statement = (
        select(DeliveryAssignment)
        .where(DeliveryAssignment.deliveryman_id == deliveryman_id)
        .order_by(DeliveryAssignment.assigned_at.desc())
    )

    return list(db.scalars(statement).all())

def get_active_by_package_id(db : Session , package_id :int) :
    statement = (
        select(DeliveryAssignment)
        .where(
            DeliveryAssignment.package_id == package_id,
            DeliveryAssignment.unassigned_at.is_(None)
        )
    )

    return db.scalar(statement)



def create(db : Session , data):
    assignment = DeliveryAssignment(**data)

    db.add(assignment)
    db.flush()

    return assignment

def update(db : Session , assignment : DeliveryAssignment , data):
    for field , value in data.items():
        setattr(assignment , field , value)

    db.flush()

    return assignment
