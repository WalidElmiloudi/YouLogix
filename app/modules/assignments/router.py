
from fastapi import APIRouter, Depends, status
from sqlalchemy.orm import Session

from app.core.database import get_db
from app.core.dependencies import get_current_active_user, require_roles

from app.modules.assignments import service
from app.modules.assignments.schemas import AssignmentCreate, AssignmentResponse , AssignmentEnd

router = APIRouter(prefix="/assignments", tags=["Assignments"])


@router.post("/", response_model=AssignmentResponse, status_code=status.HTTP_201_CREATED)
def assign_package(
    data: AssignmentCreate,
    db: Session = Depends(get_db),
    current_user=Depends(require_roles("admin", "manager")),
):
    return service.assign_package(db, data, current_user)


@router.get("/me", response_model=list[AssignmentResponse])
def get_my_assignments(
    db: Session = Depends(get_db),
    current_user=Depends(require_roles("deliveryman")),
):
    return service.get_my_assignments(db, current_user.id)


@router.get("/package/{package_id}", response_model=list[AssignmentResponse])
def get_package_assignments(
    package_id: int,
    db: Session = Depends(get_db),
    current_user=Depends(require_roles("admin", "manager")),
):
    return service.get_package_assignments(db, package_id)


@router.get("/deliveryman/{deliveryman_id}", response_model=list[AssignmentResponse])
def get_deliveryman_assignments(
    deliveryman_id: int,
    db: Session = Depends(get_db),
    current_user=Depends(require_roles("admin", "manager")),
):
    return service.get_deliveryman_assignments(db, deliveryman_id)


@router.get("/{assignment_id}", response_model=AssignmentResponse)
def get_assignment(
    assignment_id: int,
    db: Session = Depends(get_db),
    current_user=Depends(get_current_active_user),
):
    return service.get_assignment_by_id(db, assignment_id, current_user)


@router.patch("/{assignment_id}/end", response_model=AssignmentResponse)
def end_assignment(
    assignment_id: int,
    db: Session = Depends(get_db),
    current_user=Depends(require_roles("admin", "manager", "deliveryman")),
):
    return service.end_assignment(db, assignment_id, current_user)


@router.patch("/{assignment_id}/reassign", response_model=AssignmentResponse)
def reassign_package(
    assignment_id: int,
    deliveryman_id: int,
    db: Session = Depends(get_db),
    current_user=Depends(require_roles("admin", "manager")),
):
    return service.reassign_package(db, assignment_id, deliveryman_id, current_user)
