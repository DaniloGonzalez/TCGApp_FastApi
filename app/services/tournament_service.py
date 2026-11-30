from datetime import date

from fastapi import HTTPException, status
from sqlalchemy import func
from sqlmodel import Session, select

from app.db.models import Tournament, utc_now
from app.schemas.tournament import TournamentCreate, TournamentUpdate


def list_tournaments(
    session: Session,
    nombre: str | None,
    juego: str | None,
    estado: str | None,
    limit: int,
    offset: int,
) -> tuple[list[Tournament], int]:
    statement = select(Tournament)
    count_statement = select(func.count()).select_from(Tournament)
    if nombre:
        condition = Tournament.nombre.ilike(f"%{nombre.strip()}%")
        statement = statement.where(condition)
        count_statement = count_statement.where(condition)
    if juego:
        condition = Tournament.juego.ilike(f"%{juego.strip()}%")
        statement = statement.where(condition)
        count_statement = count_statement.where(condition)
    if estado:
        statement = statement.where(Tournament.estado == estado)
        count_statement = count_statement.where(Tournament.estado == estado)

    total = session.exec(count_statement).one()
    items = session.exec(statement.order_by(Tournament.fecha).offset(offset).limit(limit)).all()
    return items, total


def get_tournament(session: Session, tournament_id: str) -> Tournament:
    tournament = session.get(Tournament, tournament_id)
    if tournament is None:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Torneo no encontrado")
    return tournament


def create_tournament(session: Session, data: TournamentCreate) -> Tournament:
    tournament = Tournament(**data.model_dump())
    session.add(tournament)
    session.commit()
    session.refresh(tournament)
    return tournament


def update_tournament(session: Session, tournament_id: str, data: TournamentUpdate) -> Tournament:
    tournament = get_tournament(session, tournament_id)
    for field, value in data.model_dump().items():
        setattr(tournament, field, value)
    tournament.updated_at = utc_now()
    session.add(tournament)
    session.commit()
    session.refresh(tournament)
    return tournament


def delete_tournament(session: Session, tournament_id: str) -> None:
    tournament = get_tournament(session, tournament_id)
    session.delete(tournament)
    session.commit()


def seed_demo_tournaments(session: Session) -> None:
    if session.exec(select(Tournament.id)).first() is not None:
        return

    examples = [
        Tournament(
            id="gundam-santiago-cup",
            nombre="Gundam Santiago Cup",
            descripcion="Torneo competitivo de Gundam Card Game.",
            juego="Gundam Card Game",
            fecha=date(2026, 9, 15),
            formato="Standard",
            inscritos=18,
            cupo=32,
            estado="Inscripciones abiertas",
        ),
        Tournament(
            id="pokemon-league-challenge",
            nombre="Pokémon League Challenge",
            descripcion="Torneo para jugadores de Pokémon Trading Card Game.",
            juego="Pokémon TCG",
            fecha=date(2026, 9, 22),
            formato="Standard",
            inscritos=12,
            cupo=16,
            estado="Inscripciones abiertas",
        ),
        Tournament(
            id="grand-line-tournament",
            nombre="Grand Line Tournament",
            descripcion="Torneo competitivo de One Piece Card Game.",
            juego="One Piece Card Game",
            fecha=date(2026, 9, 28),
            formato="Standard",
            inscritos=8,
            cupo=24,
            estado="Próximamente",
        ),
    ]
    session.add_all(examples)
    session.commit()
