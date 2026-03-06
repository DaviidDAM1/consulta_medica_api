from sqlalchemy.orm import Session
from . import models, schemas


# Crear cita médica
def crear_consulta(db: Session, consulta: schemas.ConsultaCreate):
    nueva_consulta = models.ConsultaMedica(**consulta.dict())
    db.add(nueva_consulta)
    db.commit()
    db.refresh(nueva_consulta)
    return nueva_consulta


# Obtener todas las consultas
def obtener_consultas(db: Session):
    return db.query(models.ConsultaMedica).all()


# Obtener por ID
def obtener_consulta(db: Session, consulta_id: int):
    return db.query(models.ConsultaMedica).filter(
        models.ConsultaMedica.id == consulta_id
    ).first()


# Actualizar consulta (estado o diagnóstico)
def actualizar_consulta(db: Session, consulta_id: int, datos: schemas.ConsultaUpdate):
    consulta = obtener_consulta(db, consulta_id)
    if consulta:
        for key, value in datos.dict(exclude_unset=True).items():
            setattr(consulta, key, value)
        db.commit()
        db.refresh(consulta)
    return consulta


# Eliminar consulta
def eliminar_consulta(db: Session, consulta_id: int):
    consulta = obtener_consulta(db, consulta_id)
    if consulta:
        db.delete(consulta)
        db.commit()
    return consulta