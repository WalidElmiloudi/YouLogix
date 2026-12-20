from fastapi import APIRouter, Depends, status
from sqlalchemy.orm import Session

from app.core.database import get_db
from app.core.dependencies import get_current_active_user, require_roles
from app.shared.pagination import Limit , Skip

from app.modules.packages import service
from app.modules.packages.schemas import (
    PackageCreate,
    PackageUpdate,
    PackageStatusUpdate,
    PackageResponse,
)

router = APIRouter(prefix="/packages", tags=["Packages"])


@router.post("/", response_model=PackageResponse, status_code=status.HTTP_201_CREATED)
def create_package(
    data: PackageCreate,
    db: Session = Depends(get_db),
    current_user=Depends(require_roles("sender")),
):
    return service.create_package(db, data , current_user)


@router.get("/", response_model=list[PackageResponse])
def get_all_packages(
    skip: Skip = 0,
    limit: Limit = 100,
    db: Session = Depends(get_db),
    current_user=Depends(require_roles("admin", "manager")),
):
    return service.get_all_packages(db, skip, limit)


@router.get("/my", response_model=list[PackageResponse])
def get_my_packages(
    db: Session = Depends(get_db),
    current_user=Depends(require_roles("sender")),
):
    return service.get_packages_by_sender(db, current_user.id)


@router.get("/tracking/{tracking_number}", response_model=PackageResponse)
def track_package(
    tracking_number: str,
    db: Session = Depends(get_db),
    current_user=Depends(get_current_active_user),
):
    return service.get_package_by_tracking_number(db, tracking_number)


@router.get("/recipient/{recipient_id}", response_model=list[PackageResponse])
def get_recipient_packages(
    recipient_id: int,
    db: Session = Depends(get_db),
    current_user=Depends(require_roles("admin", "manager")),
):
    return service.get_packages_by_recipient(db, recipient_id)


@router.get("/{package_id}", response_model=PackageResponse)
def get_package(
    package_id: int,
    db: Session = Depends(get_db),
    current_user=Depends(get_current_active_user),
):
    return service.get_package_by_id(db, package_id , current_user)


@router.patch("/{package_id}", response_model=PackageResponse)
def update_package(
    package_id: int,
    data: PackageUpdate,
    db: Session = Depends(get_db),
    current_user=Depends(require_roles("admin", "manager", "sender")),
):
    return service.update_package(db, package_id , data , current_user)


@router.patch("/{package_id}/status", response_model=PackageResponse)
def update_package_status(
    package_id: int,
    data: PackageStatusUpdate,
    db: Session = Depends(get_db),
    current_user=Depends(require_roles("admin", "manager", "deliveryman")),
):
    return service.update_package_status(db, package_id, data, current_user)


@router.patch("/{package_id}/cancel", response_model=PackageResponse)
def cancel_package(
    package_id: int,
    db: Session = Depends(get_db),
    current_user=Depends(require_roles("admin", "manager", "sender")),
):
    return service.cancel_package(db, package_id, current_user)
