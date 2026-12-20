from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from app.core.database import get_db
from app.core.dependencies import get_current_active_user

from app.modules.history import service
from app.modules.history.schemas import HistoryStatusResponse

router = APIRouter(prefix="/history", tags=["Package History"])


@router.get("/package/{package_id}", response_model=list[HistoryStatusResponse])
def get_package_history(
    package_id: int,
    db: Session = Depends(get_db),
    current_user=Depends(get_current_active_user),
):
    return service.get_package_history(db, package_id, current_user)


@router.get("/{history_id}", response_model=HistoryStatusResponse)
def get_history_record(
    history_id: int,
    db: Session = Depends(get_db),
    current_user=Depends(get_current_active_user),
):
    return service.get_history_by_id(db, history_id, current_user)
