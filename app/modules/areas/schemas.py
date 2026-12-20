from datetime import datetime

from pydantic import BaseModel , Field , EmailStr , ConfigDict

class AreaBase(BaseModel):
    name : str = Field(min_length = 2 , max_length = 100)
    postal_code : str = Field(min_length = 5 , max_length = 10)
    city : str = Field(min_length = 2 , max_length = 30)

class AreaCreate(AreaBase):
    pass

class AreaUpdate(BaseModel):
    name : str | None = Field(default = None , min_length = 2 , max_length = 100)
    postal_code : str | None = Field(default = None , min_length = 5 , max_length = 10)
    city : str | None = Field(default = None , min_length = 2 , max_length = 30)
    is_active : bool | None =None

class AreaResponse(AreaBase):
    id : int
    is_active : bool
    created_at : datetime

    model_config = ConfigDict(from_attributes = True)