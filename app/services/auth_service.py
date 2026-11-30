from fastapi import HTTPException, status
from sqlmodel import Session, select

from app.core.security import create_access_token, hash_password, verify_password
from app.db.models import User, utc_now
from app.schemas.auth import LoginRequest
from app.schemas.user import UserRegister


def normalize_email(email: str) -> str:
    return email.strip().lower()


def create_player(session: Session, data: UserRegister) -> User:
    email = normalize_email(str(data.email))
    existing = session.exec(select(User).where(User.email == email)).first()
    if existing:
        raise HTTPException(status_code=status.HTTP_409_CONFLICT, detail="Ya existe una cuenta con ese correo")

    user = User(
        nombre=data.nombre.strip(),
        email=email,
        password_hash=hash_password(data.password),
        rol="jugador",
    )
    session.add(user)
    session.commit()
    session.refresh(user)
    return user


def authenticate(session: Session, data: LoginRequest) -> tuple[User, str] | None:
    email = normalize_email(str(data.email))
    user = session.exec(select(User).where(User.email == email)).first()
    if user is None or not user.activo or not verify_password(data.password, user.password_hash):
        return None
    return user, create_access_token(user.id, user.rol)


def create_demo_users(session: Session) -> None:
    demo_users = [
        ("Administrador", "admin@tcgapp.cl", "admin123", "admin"),
        ("Jugador TCG", "user@tcgapp.cl", "user123", "jugador"),
    ]
    for nombre, email, password, rol in demo_users:
        if session.exec(select(User).where(User.email == email)).first() is None:
            session.add(
                User(
                    nombre=nombre,
                    email=email,
                    password_hash=hash_password(password),
                    rol=rol,
                    created_at=utc_now(),
                    updated_at=utc_now(),
                )
            )
    session.commit()
