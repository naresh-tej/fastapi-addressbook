from pydantic import BaseModel, Field, validator
from datetime import datetime
from typing import Optional

class AddressBase(BaseModel):
    name: str = Field(..., min_length=1, max_length=200)
    street: Optional[str] = Field(None, max_length=300)
    city: Optional[str] = Field(None, max_length=200)
    latitude: float = Field(..., description="Latitude in decimal degrees")
    longitude: float = Field(..., description="Longitude in decimal degrees")

    @validator("latitude")
    def check_lat(cls, v):
        if not (-90 <= v <= 90):
            raise ValueError("latitude must be between -90 and 90")
        return round(v, 8)

    @validator("longitude")
    def check_lon(cls, v):
        if not (-180 <= v <= 180):
            raise ValueError("longitude must be between -180 and 180")
        return round(v, 8)

class AddressCreate(AddressBase):
    pass

class AddressUpdate(BaseModel):
    name: Optional[str] = Field(None, min_length=1, max_length=200)
    street: Optional[str] = Field(None, max_length=300)
    city: Optional[str] = Field(None, max_length=200)
    latitude: Optional[float] = None
    longitude: Optional[float] = None

    @validator("latitude")
    def check_lat_optional(cls, v):
        if v is None:
            return v
        if not (-90 <= v <= 90):
            raise ValueError("latitude must be between -90 and 90")
        return round(v, 8)

    @validator("longitude")
    def check_lon_optional(cls, v):
        if v is None:
            return v
        if not (-180 <= v <= 180):
            raise ValueError("longitude must be between -180 and 180")
        return round(v, 8)

class AddressRead(AddressBase):
    id: int
    created_at: datetime

    class Config:
        orm_mode = True

