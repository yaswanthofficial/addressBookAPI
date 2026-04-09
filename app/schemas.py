from pydantic import BaseModel, Field, validator
from typing import Optional, List
from .config import settings

class AddressBase(BaseModel):
    name: str = Field(..., min_length=1, max_length=255, description="Address name")
    latitude: float = Field(..., ge=settings.MIN_LATITUDE, le=settings.MAX_LATITUDE, description="Latitude coordinate")
    longitude: float = Field(..., ge=settings.MIN_LONGITUDE, le=settings.MAX_LONGITUDE, description="Longitude coordinate")

class AddressCreate(AddressBase):
    pass

class AddressResponse(AddressBase):
    id: int
    
    class Config:
        from_attributes = True

class AddressUpdate(AddressBase):
    name: Optional[str] = Field(None, min_length=1, max_length=255)
    latitude: Optional[float] = Field(None, ge=settings.MIN_LATITUDE, le=settings.MAX_LATITUDE)
    longitude: Optional[float] = Field(None, ge=settings.MIN_LONGITUDE, le=settings.MAX_LONGITUDE)

class NearbyAddressesResponse(BaseModel):
    addresses: List[AddressResponse]
    total_count: int
    search_center: dict
    search_distance_km: float

class ErrorResponse(BaseModel):
    detail: str
    error_code: Optional[str] = None
