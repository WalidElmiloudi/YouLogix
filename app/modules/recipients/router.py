
from fastapi import APIRouter, Depends, status
from sqlalchemy.orm import Session

from app.core.database import get_db
from app.core.dependencies import require_roles
from app.shared.pagination import Limit , Skip

from app.modules.recipients import service
from app.modules.recipients.schemas import (
    RecipientCreate,
    RecipientUpdate,
    RecipientResponse,
)

router = APIRouter(prefix="/recipients", tags=["Recipients"])


@router.post("/", response_model=RecipientResponse, status_code=status.HTTP_201_CREATED)
def create_recipient(
    data: RecipientCreate,
    db: Session = Depends(get_db),
    current_user=Depends(require_roles("sender", "admin", "manager")),
):
    return service.create_recipient(db, data)


@router.get("/", response_model=list[RecipientResponse])
def get_all_recipients(
    skip: Skip = 0,
    limit: Limit = 100,
    db: Session = Depends(get_db),
    current_user=Depends(require_roles("admin", "manager")),
):
    return service.get_all_recipients(db, skip, limit)


@router.get("/{recipient_id}", response_model=RecipientResponse)
def get_recipient(
    recipient_id: int,
    db: Session = Depends(get_db),
    current_user=Depends(require_roles("admin", "manager", "sender")),
):
    return service.get_recipient_by_id(db, recipient_id)


@router.patch("/{recipient_id}", response_model=RecipientResponse)
def update_recipient(
    recipient_id: int,
    data: RecipientUpdate,
    db: Session = Depends(get_db),
    current_user=Depends(require_roles("admin", "manager", "sender")),
):
    return service.update_recipient(db, recipient_id, data)
