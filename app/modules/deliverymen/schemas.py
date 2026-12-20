from datetime import datetime

from pydantic import BaseModel , Field , ConfigDict

class DeliverymanBase(BaseModel):
    first_name : str = Field(min_length = 2 , max_length = 100)
    last_name : str = Field(min_length = 2 , max_length = 100)
    phone : str = Field(min_length = 8 , max_length = 20)
    vehicle : str = Field(min_length = 2 , max_length = 100)

class DeliverymanCreate(DeliverymanBase):
    user_id : int
    assigned_area_id : int

class DeliverymanUpdate(BaseModel):
    first_name : str | None = Field(default = None , min_length = 2 , max_length = 100)
    last_name : str | None = Field(default = None , min_length = 2 , max_length = 100)
    phone : str | None = Field(default = None , min_length = 8 , max_length = 20)
    vehicle : str | None = Field(default = None , min_length = 2 , max_length = 100)
    assigned_area_id : int | None = Field(default = None)

class DeliverymanAreaUpdate(BaseModel):
    assigned_area_id : int

class DeliverymanResponse(DeliverymanBase):
    id : int
    user_id : int
    assigned_area_id: int
    created_at : datetime

    model_config = ConfigDict(from_attributes = True)