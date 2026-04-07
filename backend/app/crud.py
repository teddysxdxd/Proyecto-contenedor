from sqlalchemy.orm import Session
from sqlalchemy import func
from models import PuntoInteres
from schemas import PuntoInteresCreate, PuntoInteresUpdate
from geoalchemy2.functions import ST_MakePoint, ST_DistanceSphere

def get_punto(db: Session, punto_id: int):
    return db.query(PuntoInteres).filter(PuntoInteres.id == punto_id).first()

def get_puntos(db: Session, skip: int = 0, limit: int = 100, categoria: str = None):
    query = db.query(PuntoInteres)
    if categoria:
        query = query.filter(PuntoInteres.categoria == categoria)
    return query.offset(skip).limit(limit).all()

def create_punto(db: Session, punto: PuntoInteresCreate):
    punto_geom = func.ST_SetSRID(ST_MakePoint(punto.longitud, punto.latitud), 4326)
    
    db_punto = PuntoInteres(
        nombre=punto.nombre,
        descripcion=punto.descripcion,
        latitud=punto.latitud,
        longitud=punto.longitud,
        categoria=punto.categoria,
        ubicacion_geom=punto_geom
    )
    db.add(db_punto)
    db.commit()
    db.refresh(db_punto)
    return db_punto

def update_punto(db: Session, punto_id: int, punto: PuntoInteresUpdate):
    db_punto = get_punto(db, punto_id)
    if not db_punto:
        return None
    
    update_data = punto.dict(exclude_unset=True)
    for key, value in update_data.items():
        setattr(db_punto, key, value)
    
    db.commit()
    db.refresh(db_punto)
    return db_punto

def delete_punto(db: Session, punto_id: int):
    db_punto = get_punto(db, punto_id)
    if db_punto:
        db.delete(db_punto)
        db.commit()
        return True
    return False

def buscar_por_proximidad(db: Session, latitud: float, longitud: float, radio_km: float):
    radio_m = radio_km * 1000
    
    query = db.query(PuntoInteres).filter(
        func.ST_DistanceSphere(
            PuntoInteres.ubicacion_geom,
            func.ST_SetSRID(ST_MakePoint(longitud, latitud), 4326)
        ) <= radio_m
    )
    return query.all()

def obtener_categorias(db: Session):
    categorias = db.query(PuntoInteres.categoria).distinct().all()
    return [cat[0] for cat in categorias]