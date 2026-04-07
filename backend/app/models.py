from sqlalchemy import Column, Integer, String, Float, DateTime, func
from geoalchemy2 import Geometry
from database import Base

class PuntoInteres(Base):
    __tablename__ = "puntos_interes"
    
    id = Column(Integer, primary_key=True, index=True)
    nombre = Column(String(100), nullable=False, index=True)
    descripcion = Column(String(500))
    latitud = Column(Float, nullable=False)
    longitud = Column(Float, nullable=False)
    categoria = Column(String(50), nullable=False, index=True)
    ubicacion_geom = Column(Geometry('POINT', srid=4326))
    created_at = Column(DateTime, server_default=func.now())
    updated_at = Column(DateTime, onupdate=func.now())