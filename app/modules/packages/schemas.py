
from datetime import datetime
from decimal import Decimal

from pydantic import (
    BaseModel,
    ConfigDict,
    Field,
)


class PackageBase(BaseModel):
    description: str = Field(min_length=3, max_length=1000)
    weight: Decimal = Field(gt=0,max_digits=10,decimal_places=2)
    priority: str = Field(default="normal", max_length=20)
    sender_id: int
    recipient_id: int
    area_id: int
    destination_address: str = Field(min_length=5,max_length=255)
    destination_city: str = Field(min_length=2,max_length=100)


class PackageCreate(PackageBase):
    pass


class PackageUpdate(BaseModel):
    description: str | None = Field(default=None,min_length=3,max_length=1000)
    weight: Decimal | None = Field(default=None,gt=0,max_digits=10,decimal_places=2)
    priority: str | None = Field(default=None,max_length=20)
    destination_address: str | None = Field(default=None,min_length=5,max_length=255)
    destination_city: str | None = Field(default=None,min_length=2,max_length=100)


class PackageStatusUpdate(BaseModel):
    new_status: str = Field(min_length=3, max_length=30)
    note: str | None = None


class PackageResponse(PackageBase):
    id: int
    tracking_number: str
    status: str
    created_at: datetime
    updated_at: datetime

    model_config = ConfigDict(from_attributes=True)
