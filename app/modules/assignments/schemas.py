
from datetime import datetime

from pydantic import BaseModel, ConfigDict, Field


class AssignmentCreate(BaseModel):
    package_id: int
    deliveryman_id: int

class AssignmentEnd(BaseModel):
    status: str = Field(default="completed",max_length=30)


class AssignmentResponse(BaseModel):
    id: int
    package_id: int
    deliveryman_id: int
    assigned_by_user_id: int
    assigned_at: datetime
    unassigned_at: datetime | None
    status: str

    model_config = ConfigDict(from_attributes=True)
