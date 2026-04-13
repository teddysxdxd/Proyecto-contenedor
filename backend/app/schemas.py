from pydantic import BaseModel, Field, field_validator
from typing import Optional
from datetime import datetime

class PuntoInteresBase(BaseModel):
    nombre: str = Field(..., min_length=1, max_length=100, example="Lago de Atitlán")
    descripcion: str = Field(..., max_length=500, example="Hermoso lago rodeado de volcanes")
    latitud: float = Field(..., ge=-90, le=90, example=14.6969)
    longitud: float = Field(..., ge=-180, le=180, example=-91.1836)
    categoria: str = Field(..., example="natural")
    
    # Validadores adicionales
    @field_validator('categoria')
    @classmethod
    def validar_categoria(cls, v):
        categorias_validas = ['cultural', 'natural', 'gastronómico', 'transporte', 'arquitectura']
        if v not in categorias_validas:
            raise ValueError(f'Categoría debe ser una de: {", ".join(categorias_validas)}')
        return v

class PuntoInteresCreate(PuntoInteresBase):
    pass

class PuntoInteresResponse(PuntoInteresBase):
    id: int
    created_at: datetime
    updated_at: Optional[datetime] = None
    
    class Config:
        from_attributes = True

class PuntoInteresUpdate(BaseModel):
    nombre: Optional[str] = Field(None, min_length=1, max_length=100, example="Nombre actualizado")
    descripcion: Optional[str] = Field(None, max_length=500, example="Descripción actualizada")
    categoria: Optional[str] = Field(None, example="cultural")
    
    @field_validator('categoria')
    @classmethod
    def validar_categoria(cls, v):
        if v is not None:
            categorias_validas = ['cultural', 'natural', 'gastronómico', 'transporte', 'arquitectura']
            if v not in categorias_validas:
                raise ValueError(f'Categoría debe ser una de: {", ".join(categorias_validas)}')
        return v

class BusquedaProximidad(BaseModel):
    latitud: float = Field(..., ge=-90, le=90, example=14.6349, description="Latitud del centro de búsqueda")
    longitud: float = Field(..., ge=-180, le=180, example=-90.5069, description="Longitud del centro de búsqueda")
    radio_km: float = Field(..., ge=0.1, le=100, example=5, description="Radio de búsqueda en kilómetros")