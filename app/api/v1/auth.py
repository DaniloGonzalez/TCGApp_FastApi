from fastapi import APIRouter, HTTPException, status

from app.api.deps import CurrentUser, SessionDep
from app.schemas.auth import LoginRequest
from app.schemas.user import TokenResponse, UserPublic, UserRegister
from app.services.auth_service import authenticate, create_player

router = APIRouter(prefix="/auth", tags=["Autenticación"])


@router.post("/register", response_model=UserPublic, status_code=status.HTTP_201_CREATED)
def register(data: UserRegister, session: SessionDep):
    """Registra un jugador. El rol siempre se asigna en el servidor."""
    return create_player(session, data)


@router.post("/login", response_model=TokenResponse)
def login(data: LoginRequest, session: SessionDep):
    """Valida las credenciales y entrega un JWT Bearer."""
    result = authenticate(session, data)
    if result is None:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Correo o contraseña incorrectos",
            headers={"WWW-Authenticate": "Bearer"},
        )
    user, token = result
    return TokenResponse(access_token=token, user=user)


@router.get("/me", response_model=UserPublic)
def me(user: CurrentUser):
    """Devuelve el perfil del usuario autenticado, sin datos sensibles."""
    return user
