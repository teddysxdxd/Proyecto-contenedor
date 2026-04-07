from sqlalchemy import create_engine, text
from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy.orm import sessionmaker
from sqlalchemy.exc import OperationalError
import os
import time

DATABASE_URL = os.getenv("DATABASE_URL", "postgresql://postgres:postgres123@localhost:5432/puntos_interes")

# Función para crear engine con reintentos
def create_engine_with_retry():
    retries = 5
    while retries > 0:
        try:
            engine = create_engine(
                DATABASE_URL,
                pool_size=10,
                max_overflow=20,
                pool_pre_ping=True
            )
            # Probar conexión
            with engine.connect() as conn:
                conn.execute(text("SELECT 1"))
            print("✅ Conexión a base de datos establecida")
            return engine
        except OperationalError as e:
            print(f"⚠️ Error de conexión: {e}")
            print(f"Reintentando en 3 segundos... (quedan {retries-1} intentos)")
            time.sleep(3)
            retries -= 1
    raise Exception("No se pudo conectar a la base de datos después de varios intentos")

engine = create_engine_with_retry()
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)
Base = declarative_base()

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

def init_db():
    from models import PuntoInteres
    Base.metadata.create_all(bind=engine)
    
    with engine.connect() as conn:
        conn.execute(text("CREATE EXTENSION IF NOT EXISTS postgis"))
        conn.commit()
    print("✅ Base de datos inicializada")