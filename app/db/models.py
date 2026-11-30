from datetime import date, datetime, timezone
from typing import Literal
from uuid import uuid4

from sqlmodel import Field, SQLModel


def utc_now() -> datetime:
    return datetime.now(timezone.utc)


class User(SQLModel, table=True):
    id: str = Field(default_factory=lambda: str(uuid4()), primary_key=True)
    nombre: str = Field(min_length=1, max_length=120)
    email: str = Field(index=True, unique=True, max_length=254)
    password_hash: str
    rol: Literal["admin", "jugador"] = Field(default="jugador", index=True)
    activo: bool = Field(default=True)
    created_at: datetime = Field(default_factory=utc_now)
    updated_at: datetime = Field(default_factory=utc_now)


class Tournament(SQLModel, table=True):
    id: str = Field(default_factory=lambda: str(uuid4()), primary_key=True)
    nombre: str = Field(index=True, min_length=1, max_length=140)
    descripcion: str = Field(min_length=1, max_length=2000)
    juego: str = Field(index=True, min_length=1, max_length=100)
    fecha: date
    formato: str = Field(min_length=1, max_length=80)
    inscritos: int = Field(default=0, ge=0)
    cupo: int = Field(ge=1)
    estado: str = Field(default="Inscripciones abiertas", index=True, max_length=40)
    created_at: datetime = Field(default_factory=utc_now)
    updated_at: datetime = Field(default_factory=utc_now)
