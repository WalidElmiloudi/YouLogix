from sqlalchemy.orm import Session

from app.modules.assignments import repository
from app.modules.assignments.schemas import AssignmentCreate , AssignmentEnd

from fastapi import HTTPException, status

def assign_package(
        db : Session,
        data : AssignmentCreate
) :
    assignment = data.model_dump()
    try :
        assignment = repository.create(db , assignment)

        db.commit()
        db.refresh(assignment)

        return assignment
    except Exception :
        db.rollback()
        raise

def get_assignment_by_id(
        db: Session,
        assignment_id: int
):
    assignment = repository.get_by_id(db, assignment_id)

    if not assignment:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Assignment not found"
        )

    return assignment

def get_package_assignments(
        db: Session,
        package_id : int
):
    return repository.get_by_package_id(db, package_id)

def get_deliveryman_assignments(
        db: Session,
        deliveryman_id : int
):
    return repository.get_by_deliveryman_id(db, deliveryman_id)

def end_assignment(
        db :  Session ,
        data : AssignmentEnd,
        assignment_id : int
) :
    assignment = get_assignment_by_id(db , assignment_id)

    update_data = data.model_dump(exclude_unset = True)

    try :
        assignment = repository.update(db , assignment , update_data)

        db.commit()
        db.refresh(assignment)

        return assignment
    except Exception :
        db.rollback()
        raise

