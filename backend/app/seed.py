from database import SessionLocal
from models import PuntoInteres
from schemas import PuntoInteresCreate
import crud

def seed_database():
    db = SessionLocal()
    
    # Verificar si ya hay datos
    count = db.query(PuntoInteres).count()
    if count > 0:
        print(f"⚠️ La base de datos ya tiene {count} puntos.")
        respuesta = input("¿Deseas eliminar todos los datos existentes y cargar nuevos? (s/n): ")
        if respuesta.lower() != 's':
            print("❌ Seeding cancelado.")
            db.close()
            return
        
        # Eliminar todos los puntos existentes
        db.query(PuntoInteres).delete()
        db.commit()
        print(f"✅ Eliminados {count} puntos existentes.")
    
    # Puntos de ejemplo (ahora en Guatemala)
    puntos_ejemplo = [
        PuntoInteresCreate(
            nombre="Lago de Atitlán",
            descripcion="Hermoso lago rodeado de tres volcanes en Sololá",
            latitud=14.6969,
            longitud=-91.1836,
            categoria="natural"
        ),
        PuntoInteresCreate(
            nombre="Antigua Guatemala",
            descripcion="Ciudad colonial, Patrimonio de la Humanidad por UNESCO",
            latitud=14.5567,
            longitud=-90.7329,
            categoria="cultural"
        ),
        PuntoInteresCreate(
            nombre="Tikal",
            descripcion="Impresionante ciudad maya en medio de la selva de Petén",
            latitud=17.2220,
            longitud=-89.6237,
            categoria="cultural"
        ),
        PuntoInteresCreate(
            nombre="Volcán Pacaya",
            descripcion="Volcán activo donde puedes ver lava cercana",
            latitud=14.3814,
            longitud=-90.6008,
            categoria="natural"
        ),
        PuntoInteresCreate(
            nombre="Castillo de San Felipe",
            descripcion="Fortaleza española en el Lago de Izabal",
            latitud=15.6400,
            longitud=-88.9933,
            categoria="cultural"
        ),
        PuntoInteresCreate(
            nombre="Semuc Champey",
            descripcion="Puentes naturales de piedra caliza con piscinas turquesas",
            latitud=15.5333,
            longitud=-89.9500,
            categoria="natural"
        ),
        PuntoInteresCreate(
            nombre="Chichicastenango",
            descripcion="Famoso mercado maya y iglesia de Santo Tomás",
            latitud=14.9444,
            longitud=-91.1111,
            categoria="cultural"
        ),
        PuntoInteresCreate(
            nombre="Catedral Metropolitana",
            descripcion="Catedral principal de la Ciudad de Guatemala",
            latitud=14.6429,
            longitud=-90.5127,
            categoria="arquitectura"
        ),
        PuntoInteresCreate(
            nombre="Mercado Central",
            descripcion="Mercado típico con artesanías y comida guatemalteca",
            latitud=14.6418,
            longitud=-90.5123,
            categoria="gastronómico"
        ),
        PuntoInteresCreate(
            nombre="Aeropuerto La Aurora",
            descripcion="Principal aeropuerto internacional de Guatemala",
            latitud=14.5833,
            longitud=-90.5275,
            categoria="transporte"
        )
    ]
    
    # Insertar nuevos puntos
    for punto in puntos_ejemplo:
        crud.create_punto(db, punto)
        print(f"✅ Creado: {punto.nombre} ({punto.categoria})")
    
    db.close()
    print(f"\n🎉 Seeding completado! {len(puntos_ejemplo)} puntos creados en Guatemala.")

if __name__ == "__main__":
    seed_database()