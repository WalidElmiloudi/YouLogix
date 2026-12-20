from datetime import datetime, timezone

from fastapi import HTTPException, status
from sqlalchemy.orm import Session

from app.modules.assignments import repository
from app.modules.assignments.models import DeliveryAssignment
from app.modules.assignments.schemas import AssignmentCreate

from app.modules.packages import repository as package_repository
from app.modules.deliverymen import repository as deliveryman_repository


def assign_package(
    db: Session,
    data: AssignmentCreate,
    current_user
):
    package = package_repository.get_by_id(db, data.package_id)

    if not package:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Package not found."
        )

    deliveryman = deliveryman_repository.get_by_id(
        db, data.deliveryman_id
    )

    if not deliveryman:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Deliveryman not found."
        )

    if not deliveryman.user.is_active:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Deliveryman account is inactive."
        )

    if package.status in ["delivered", "cancelled"]:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Cannot assign a completed or cancelled package."
        )

    existing_assignment = repository.get_active_by_package_id(
        db, package.id
    )

    if existing_assignment:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Package already has an active assignment."
        )

    try:
        assignment = DeliveryAssignment(
            package_id=package.id,
            deliveryman_id=deliveryman.id,
            assigned_by_user_id=current_user.id,
            status="active"
        )

        assignment = repository.create(db, assignment)

        db.commit()
        db.refresh(assignment)

        return assignment

    except Exception:
        db.rollback()
        raise


def get_assignment_by_id(
    db: Session,
    assignment_id: int,
    current_user
):
    assignment = repository.get_by_id(db, assignment_id)

    if not assignment:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Assignment not found."
        )

    if current_user.role == "deliveryman":
        deliveryman = deliveryman_repository.get_by_user_id(
            db, current_user.id
        )

        if not deliveryman or assignment.deliveryman_id != deliveryman.id:
            raise HTTPException(
                status_code=status.HTTP_403_FORBIDDEN,
                detail="You cannot access this assignment."
            )

    return assignment


def get_package_assignments(db: Session, package_id: int):
    package = package_repository.get_by_id(db, package_id)

    if not package:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Package not found."
        )

    return repository.get_by_package_id(db, package_id)


def get_deliveryman_assignments(db: Session, deliveryman_id: int):
    deliveryman = deliveryman_repository.get_by_id(db, deliveryman_id)

    if not deliveryman:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Deliveryman not found."
        )

    return repository.get_by_deliveryman_id(db, deliveryman.id)


def get_my_assignments(db: Session, user_id: int):
    deliveryman = deliveryman_repository.get_by_user_id(db, user_id)

    if not deliveryman:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Deliveryman profile not found."
        )

    return repository.get_by_deliveryman_id(
        db,
        deliveryman.id
    )


def get_active_assignment(db: Session, package_id: int):
    return repository.get_active_by_package_id(db, package_id)


def end_assignment(
    db: Session,
    assignment_id: int,
    current_user
):
    assignment = get_assignment_by_id(
        db, assignment_id, current_user
    )

    if assignment.status != "active":
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Assignment is already inactive."
        )

    try:
        assignment.status = "completed"
        assignment.unassigned_at = datetime.now(timezone.utc)

        repository.update(db, assignment)

        db.commit()
        db.refresh(assignment)

        return assignment

    except Exception:
        db.rollback()
        raise


def reassign_package(
    db: Session,
    assignment_id: int,
    new_deliveryman_id: int,
    current_user
):
    assignment = repository.get_by_id(db, assignment_id)

    if not assignment:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Assignment not found."
        )

    if assignment.status != "active":
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Only active assignments can be reassigned."
        )

    deliveryman = deliveryman_repository.get_by_id(
        db, new_deliveryman_id
    )

    if not deliveryman:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="New deliveryman not found."
        )

    if not deliveryman.user.is_active:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Deliveryman account is inactive."
        )

    if assignment.deliveryman_id == new_deliveryman_id:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Package is already assigned to this deliveryman."
        )

    try:
        # End the previous assignment.
        assignment.status = "reassigned"
        assignment.unassigned_at = datetime.now(timezone.utc)

        repository.update(db, assignment)

        # Create a new assignment.
        new_assignment = DeliveryAssignment(
            package_id=assignment.package_id,
            deliveryman_id=new_deliveryman_id,
            assigned_by_user_id=current_user.id,
            status="active"
        )

        new_assignment = repository.create(db, new_assignment)

        db.commit()
        db.refresh(new_assignment)

        return new_assignment

    except Exception:
        db.rollback()
        raise


def get_unassigned_packages(db: Session):
    return repository.get_unassigned_packages(db)