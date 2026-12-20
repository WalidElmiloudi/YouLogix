
from fastapi import APIRouter, Depends, status
from sqlalchemy.orm import Session

from app.core.database import get_db
from app.core.dependencies import require_roles , get_current_active_user
from app.shared.pagination import Limit , Skip

from app.modules.areas import service
from app.modules.areas.schemas import (
    AreaCreate,
    AreaUpdate,
    AreaResponse,
)

router = APIRouter(prefix="/areas", tags=["Areas"])


@router.post("/", response_model=AreaResponse, status_code=status.HTTP_201_CREATED)
def create_area(
    data: AreaCreate,
    db: Session = Depends(get_db),
    current_user=Depends(require_roles("admin", "manager")),
):
    return service.create_area(db, data)


@router.get("/", response_model=list[AreaResponse])
def get_all_areas(
    skip: Skip = 0,
    limit: Limit = 100,
    db: Session = Depends(get_db),
    current_user=Depends(require_roles("admin", "manager")),
):
    return service.get_all_areas(db, skip, limit)


@router.get("/active", response_model=list[AreaResponse])
def get_active_areas(
    db: Session = Depends(get_db),
    current_user=Depends(get_current_active_user),
):
    return service.get_active_areas(db)


@router.get("/{area_id}", response_model=AreaResponse)
def get_area(
    area_id: int,
    db: Session = Depends(get_db),
    current_user=Depends(get_current_active_user),
):
    return service.get_area_by_id(db, area_id)


@router.patch("/{area_id}", response_model=AreaResponse)
def update_area(
    area_id: int,
    data: AreaUpdate,
    db: Session = Depends(get_db),
    current_user=Depends(require_roles("admin", "manager")),
):
    return service.update_area(db, area_id, data)


@router.patch("/{area_id}/activate", response_model=AreaResponse)
def activate_area(
    area_id: int,
    db: Session = Depends(get_db),
    current_user=Depends(require_roles("admin", "manager")),
):
    return service.activate_area(db, area_id)


@router.patch("/{area_id}/deactivate", response_model=AreaResponse)
def deactivate_area(
    area_id: int,
    db: Session = Depends(get_db),
    current_user=Depends(require_roles("admin", "manager")),
):
    return service.deactivate_area(db, area_id)
