from fastapi import FastAPI, Depends, HTTPException
from sqlalchemy.orm import Session
from . import models, schemas, crud
from .database import engine, Base, get_db

# Crear tablas si no existen
Base.metadata.create_all(bind=engine)

app = FastAPI(
    title="API Consulta Médica DAVID 2 DAW",
    description="API para la gestión de consultas médicas",
    version="1.0.0"
)

# 🔹 Endpoint de salud (obligatorio según rúbrica)
from sqlalchemy import text

@app.get("/health")
def health(db: Session = Depends(get_db)):
    try:
        db.execute(text("SELECT 1"))
        return {"status": "ok", "database": "connected"}
    except Exception as e:
        return {"status": "error", "database": "disconnected"}


# 🔹 Crear consulta
@app.post("/consultas/", response_model=schemas.ConsultaResponse)
def crear_consulta(consulta: schemas.ConsultaCreate, db: Session = Depends(get_db)):
    return crud.crear_consulta(db, consulta)


# 🔹 Listar consultas
@app.get("/consultas/", response_model=list[schemas.ConsultaResponse])
def listar_consultas(db: Session = Depends(get_db)):
    return crud.obtener_consultas(db)


# 🔹 Obtener consulta por ID
@app.get("/consultas/{consulta_id}", response_model=schemas.ConsultaResponse)
def obtener_consulta(consulta_id: int, db: Session = Depends(get_db)):
    consulta = crud.obtener_consulta(db, consulta_id)
    if not consulta:
        raise HTTPException(status_code=404, detail="Consulta no encontrada")
    return consulta


# 🔹 Actualizar consulta
@app.put("/consultas/{consulta_id}", response_model=schemas.ConsultaResponse)
def actualizar_consulta(
    consulta_id: int,
    datos: schemas.ConsultaUpdate,
    db: Session = Depends(get_db),
):
    consulta = crud.actualizar_consulta(db, consulta_id, datos)
    if not consulta:
        raise HTTPException(status_code=404, detail="Consulta no encontrada")
    return consulta


# 🔹 Eliminar consulta
@app.delete("/consultas/{consulta_id}")
def eliminar_consulta(consulta_id: int, db: Session = Depends(get_db)):
    consulta = crud.eliminar_consulta(db, consulta_id)
    if not consulta:
        raise HTTPException(status_code=404, detail="Consulta no encontrada")
    return {"mensaje": "Consulta eliminada correctamente"}