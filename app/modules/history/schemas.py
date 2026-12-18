
from datetime import datetime

from pydantic import BaseModel, ConfigDict, Field


class HistoryStatusCreate(BaseModel):
    package_id: int
    old_status: str | None = None
    new_status: str
    changed_by_user_id: int
    note: str | None = Field(default=None, max_length=1000)


class HistoryStatusResponse(BaseModel):
    id: int
    package_id: int
    old_status: str | None
    new_status: str
    changed_by_user_id: int
    note: str | None
    changed_at: datetime

    model_config = ConfigDict(from_attributes=True)
