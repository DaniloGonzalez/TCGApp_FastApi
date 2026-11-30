from pydantic import EmailStr, Field

from app.schemas.common import StrictSchema


class LoginRequest(StrictSchema):
    email: EmailStr
    password: str = Field(min_length=1, max_length=128)
