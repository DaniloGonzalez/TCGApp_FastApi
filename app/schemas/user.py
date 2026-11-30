from datetime import datetime
from typing import Literal

from pydantic import EmailStr, Field

from app.schemas.common import StrictSchema


class UserRegister(StrictSchema):
    nombre: str = Field(min_length=1, max_length=120)
    email: EmailStr
    password: str = Field(min_length=8, max_length=128)


class UserPublic(StrictSchema):
    id: str
    nombre: str
    email: EmailStr
    rol: Literal["admin", "jugador"]
    activo: bool
    created_at: datetime


class TokenResponse(StrictSchema):
    access_token: str
    token_type: str = "bearer"
    user: UserPublic
