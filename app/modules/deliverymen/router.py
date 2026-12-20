
from fastapi import APIRouter, Depends, status
from sqlalchemy.orm import Session

from app.core.database import get_db
from app.core.dependencies import get_current_active_user, require_roles
from app.shared.pagination import Limit , Skip

from app.modules.deliverymen import service
from app.modules.deliverymen.schemas import (
    DeliverymanCreate,
    DeliverymanUpdate,
    DeliverymanAreaUpdate,
    DeliverymanResponse,
)

router = APIRouter(prefix="/deliverymen", tags=["Deliverymen"])


@router.post("/", response_model=DeliverymanResponse, status_code=status.HTTP_201_CREATED)
def create_deliveryman(
    data: DeliverymanCreate,
    db: Session = Depends(get_db),
    current_user=Depends(require_roles("admin", "manager")),
):
    return service.create_deliveryman(db, data)


@router.get("/", response_model=list[DeliverymanResponse])
def get_all_deliverymen(
    skip: Skip = 0,
    limit: Limit = 100,
    db: Session = Depends(get_db),
    current_user=Depends(require_roles("admin", "manager")),
):
    return service.get_all_deliverymen(db, skip, limit)


@router.get("/me", response_model=DeliverymanResponse)
def get_my_profile(
    db: Session = Depends(get_db),
    current_user=Depends(require_roles("deliveryman")),
):
    return service.get_deliveryman_by_user_id(db, current_user.id)


@router.get("/{deliveryman_id}", response_model=DeliverymanResponse)
def get_deliveryman(
    deliveryman_id: int,
    db: Session = Depends(get_db),
    current_user=Depends(require_roles("admin", "manager")),
):
    return service.get_deliveryman_by_id(db, deliveryman_id)


@router.patch("/{deliveryman_id}", response_model=DeliverymanResponse)
def update_deliveryman(
    deliveryman_id: int,
    data: DeliverymanUpdate,
    db: Session = Depends(get_db),
    current_user=Depends(require_roles("admin", "manager")),
):
    return service.update_deliveryman(db, deliveryman_id, data)


@router.patch("/{deliveryman_id}/area", response_model=DeliverymanResponse)
def assign_deliveryman_to_area(
    deliveryman_id: int,
    data: DeliverymanAreaUpdate,
    db: Session = Depends(get_db),
    current_user=Depends(require_roles("admin", "manager")),
):
    return service.assign_deliveryman_to_area(db, deliveryman_id, data)
