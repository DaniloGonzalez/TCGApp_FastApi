from datetime import date, datetime
from typing import Literal

from pydantic import Field, field_validator, model_validator

from app.schemas.common import StrictSchema

TournamentState = Literal[
    "Inscripciones abiertas",
    "Próximamente",
    "Inscripciones cerradas",
]


class TournamentFields(StrictSchema):
    nombre: str = Field(min_length=1, max_length=140)
    descripcion: str = Field(min_length=1, max_length=2000)
    juego: str = Field(min_length=1, max_length=100)
    fecha: date
    formato: str = Field(min_length=1, max_length=80)
    inscritos: int = Field(ge=0)
    cupo: int = Field(ge=1)
    estado: TournamentState

    @field_validator("nombre", "descripcion", "juego", "formato")
    @classmethod
    def strip_text(cls, value: str) -> str:
        normalized = value.strip()
        if not normalized:
            raise ValueError("El campo no puede estar vacío")
        return normalized

    @model_validator(mode="after")
    def validate_capacity(self):
        if self.inscritos > self.cupo:
            raise ValueError("Los inscritos no pueden superar el cupo")
        return self


class TournamentCreate(TournamentFields):
    pass


class TournamentUpdate(TournamentFields):
    pass


class TournamentPublic(TournamentFields):
    id: str
    created_at: datetime
    updated_at: datetime


class TournamentPage(StrictSchema):
    items: list[TournamentPublic]
    total: int
    limit: int
    offset: int
