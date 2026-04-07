from sqlalchemy.orm import Session
from database import SessionLocal, engine
from models import PuntoInteres
import crud
from schemas import PuntoInteresCreate

def seed_database():
    db = SessionLocal()
    
    count = db.query(PuntoInteres).count()
    if count > 0:
        print(f"La base de datos ya tiene {count} puntos. No se ejecutará seeding.")
        db.close()
        return
    
    puntos_ejemplo = [
        PuntoInteresCreate(
            nombre="Plaza Mayor",
            descripcion="Plaza principal del centro histórico",
            latitud=40.4168,
            longitud=-3.7038,
            categoria="cultural"
        ),
        PuntoInteresCreate(
            nombre="Parque del Retiro",
            descripcion="Parque público con jardines y estanques",
            latitud=40.4154,
            longitud=-3.6835,
            categoria="natural"
        ),
        PuntoInteresCreate(
            nombre="Museo del Prado",
            descripcion="Museo de arte con obras maestras europeas",
            latitud=40.4138,
            longitud=-3.6921,
            categoria="cultural"
        ),
        PuntoInteresCreate(
            nombre="Restaurante Botín",
            descripcion="Restaurante tradicional de cocina española",
            latitud=40.4133,
            longitud=-3.7069,
            categoria="gastronómico"
        ),
        PuntoInteresCreate(
            nombre="Estación de Atocha",
            descripcion="Principal estación de tren con jardín interior",
            latitud=40.4076,
            longitud=-3.6925,
            categoria="transporte"
        ),
        PuntoInteresCreate(
            nombre="Torre Picasso",
            descripcion="Rascacielos emblemático en el Paseo de la Castellana",
            latitud=40.4508,
            longitud=-3.6916,
            categoria="arquitectura"
        )
    ]
    
    for punto in puntos_ejemplo:
        crud.create_punto(db, punto)
        print(f"✅ Creado: {punto.nombre}")
    
    db.close()
    print(f"🎉 Seeding completado! {len(puntos_ejemplo)} puntos creados.")

if __name__ == "__main__":
    seed_database()