from pydantic import BaseModel, Field
from typing import Optional
from datetime import datetime

class PuntoInteresBase(BaseModel):
    nombre: str = Field(..., min_length=1, max_length=100)
    descripcion: str = Field(..., max_length=500)
    latitud: float = Field(..., ge=-90, le=90)
    longitud: float = Field(..., ge=-180, le=180)
    categoria: str

class PuntoInteresCreate(PuntoInteresBase):
    pass

class PuntoInteresResponse(PuntoInteresBase):
    id: int
    created_at: datetime
    updated_at: Optional[datetime]
    
    class Config:
        from_attributes = True

class PuntoInteresUpdate(BaseModel):
    nombre: Optional[str] = None
    descripcion: Optional[str] = None
    categoria: Optional[str] = None

class BusquedaProximidad(BaseModel):
    latitud: float
    longitud: float
    radio_km: float = Field(..., ge=0.1, le=100)