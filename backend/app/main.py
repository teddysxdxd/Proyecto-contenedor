from fastapi import FastAPI, Depends, HTTPException, status
from fastapi.middleware.cors import CORSMiddleware
from sqlalchemy.orm import Session
from typing import List, Optional
from sqlalchemy import func
import crud, models, schemas
from database import engine, get_db, init_db

init_db()
app = FastAPI(
    title="Sistema de Puntos de Interés",
    description="""
    ## API para gestión de puntos de interés con capacidades geoespaciales
    
    ### Características:
    - Registro de puntos con ubicación geográfica
    - Búsqueda por proximidad (geoespacial)
    - Filtrado por categorías
    - Estadísticas en tiempo real
    
    ### Categorías disponibles:
    - `cultural` - Museos, monumentos, sitios históricos
    - `natural` - Parques, lagos, volcanes, reservas
    - `gastronómico` - Restaurantes, mercados, comidas típicas
    - `transporte` - Aeropuertos, estaciones, terminales
    - `arquitectura` - Edificios emblemáticos, iglesias
    """,
    version="2.0.0",
    contact={
        "name": "Sistema de Puntos de Interés",
        "email": "soporte@puntosinteres.com",
    },
    license_info={
        "name": "MIT",
    },
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

@app.get("/health")
def health_check():
    return {"status": "healthy", "service": "puntos-interes-api"}

@app.post("/api/puntos", response_model=schemas.PuntoInteresResponse, status_code=status.HTTP_201_CREATED)
def create_punto(punto: schemas.PuntoInteresCreate, db: Session = Depends(get_db)):
    return crud.create_punto(db, punto)

@app.get("/api/puntos", response_model=List[schemas.PuntoInteresResponse])
def read_puntos(
    skip: int = 0, 
    limit: int = 100, 
    categoria: Optional[str] = None,
    db: Session = Depends(get_db)
):
    puntos = crud.get_puntos(db, skip=skip, limit=limit, categoria=categoria)
    return puntos

@app.get("/api/puntos/{punto_id}", response_model=schemas.PuntoInteresResponse)
def read_punto(punto_id: int, db: Session = Depends(get_db)):
    db_punto = crud.get_punto(db, punto_id)
    if db_punto is None:
        raise HTTPException(status_code=404, detail="Punto de interés no encontrado")
    return db_punto

@app.put("/api/puntos/{punto_id}", response_model=schemas.PuntoInteresResponse)
def update_punto(punto_id: int, punto: schemas.PuntoInteresUpdate, db: Session = Depends(get_db)):
    db_punto = crud.update_punto(db, punto_id, punto)
    if db_punto is None:
        raise HTTPException(status_code=404, detail="Punto de interés no encontrado")
    return db_punto

@app.delete("/api/puntos/{punto_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_punto(punto_id: int, db: Session = Depends(get_db)):
    if not crud.delete_punto(db, punto_id):
        raise HTTPException(status_code=404, detail="Punto de interés no encontrado")
    return None

@app.post("/api/buscar/proximidad", response_model=List[schemas.PuntoInteresResponse])
def buscar_proximidad(busqueda: schemas.BusquedaProximidad, db: Session = Depends(get_db)):
    puntos = crud.buscar_por_proximidad(db, busqueda.latitud, busqueda.longitud, busqueda.radio_km)
    return puntos

@app.get("/api/categorias")
def get_categorias(db: Session = Depends(get_db)):
    return {"categorias": crud.obtener_categorias(db)}

@app.get("/api/estadisticas")
def get_estadisticas(db: Session = Depends(get_db)):
    total = db.query(models.PuntoInteres).count()
    por_categoria = db.query(
        models.PuntoInteres.categoria, 
        func.count(models.PuntoInteres.id)
    ).group_by(models.PuntoInteres.categoria).all()
    
    return {
        "total_puntos": total,
        "puntos_por_categoria": dict(por_categoria)
    }