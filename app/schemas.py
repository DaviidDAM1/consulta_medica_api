from pydantic import BaseModel
from datetime import datetime
from typing import Optional
from enum import Enum


class EstadoEnum(str, Enum):
    Pendiente = "Pendiente"
    Confirmada = "Confirmada"
    Cancelada = "Cancelada"
    Finalizada = "Finalizada"


class ConsultaBase(BaseModel):
    nombre_paciente: str
    dni: str
    nombre_medico: str
    fecha_consulta: datetime
    motivo_consulta: str
    costo: float


class ConsultaCreate(ConsultaBase):
    pass


class ConsultaUpdate(BaseModel):
    diagnostico: Optional[str] = None
    estado: Optional[EstadoEnum] = None


class ConsultaResponse(ConsultaBase):
    id: int
    diagnostico: Optional[str]
    estado: EstadoEnum
    fecha_creacion: Optional[datetime]

    class Config:
        from_attributes = True