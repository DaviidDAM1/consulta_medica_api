from sqlalchemy import Column, Integer, String, DateTime, Text, Enum, DECIMAL, TIMESTAMP
from .database import Base
import enum


class EstadoEnum(str, enum.Enum):
    Pendiente = "Pendiente"
    Confirmada = "Confirmada"
    Cancelada = "Cancelada"
    Finalizada = "Finalizada"


class ConsultaMedica(Base):
    __tablename__ = "consultas_medicas"

    id = Column(Integer, primary_key=True, index=True)
    nombre_paciente = Column(String(100), nullable=False)
    dni = Column(String(15), unique=True, nullable=False)
    nombre_medico = Column(String(100), nullable=False)
    fecha_consulta = Column(DateTime, nullable=False)
    motivo_consulta = Column(String(255), nullable=False)
    diagnostico = Column(Text, nullable=True)
    estado = Column(Enum(EstadoEnum), default=EstadoEnum.Pendiente)
    costo = Column(DECIMAL(10, 2), nullable=False)
    fecha_creacion = Column(TIMESTAMP)