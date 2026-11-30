from fastapi import APIRouter, Query, Response, status

from app.api.deps import AdminUser, SessionDep
from app.schemas.tournament import (
    TournamentCreate,
    TournamentPage,
    TournamentPublic,
    TournamentUpdate,
)
from app.services.tournament_service import (
    create_tournament,
    delete_tournament,
    get_tournament,
    list_tournaments,
    update_tournament,
)

router = APIRouter(prefix="/torneos", tags=["Torneos"])


@router.get("", response_model=TournamentPage)
def read_tournaments(
    session: SessionDep,
    nombre: str | None = Query(default=None, max_length=140),
    juego: str | None = Query(default=None, max_length=100),
    estado: str | None = Query(default=None, max_length=40),
    limit: int = Query(default=20, ge=1, le=100),
    offset: int = Query(default=0, ge=0),
):
    """Lista torneos públicos con filtros y paginación."""
    items, total = list_tournaments(session, nombre, juego, estado, limit, offset)
    return TournamentPage(items=items, total=total, limit=limit, offset=offset)


@router.get("/{tournament_id}", response_model=TournamentPublic)
def read_tournament(tournament_id: str, session: SessionDep):
    """Obtiene el detalle público de un torneo."""
    return get_tournament(session, tournament_id)


@router.post("", response_model=TournamentPublic, status_code=status.HTTP_201_CREATED)
def add_tournament(data: TournamentCreate, session: SessionDep, _admin: AdminUser):
    """Crea un torneo (solo administrador)."""
    return create_tournament(session, data)


@router.put("/{tournament_id}", response_model=TournamentPublic)
def edit_tournament(
    tournament_id: str,
    data: TournamentUpdate,
    session: SessionDep,
    _admin: AdminUser,
):
    """Actualiza todos los campos editables de un torneo (solo administrador)."""
    return update_tournament(session, tournament_id, data)


@router.delete("/{tournament_id}", status_code=status.HTTP_204_NO_CONTENT)
def remove_tournament(tournament_id: str, session: SessionDep, _admin: AdminUser):
    """Elimina un torneo (solo administrador)."""
    delete_tournament(session, tournament_id)
    return Response(status_code=status.HTTP_204_NO_CONTENT)
