from contextlib import asynccontextmanager

from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from sqlmodel import Session

from app.api.v1.router import api_router
from app.core.config import settings
from app.db.session import create_db_and_tables, engine
from app.services.auth_service import create_demo_users
from app.services.tournament_service import seed_demo_tournaments


@asynccontextmanager
async def lifespan(_: FastAPI):
    create_db_and_tables()
    with Session(engine) as session:
        if settings.seed_demo_users:
            create_demo_users(session)
        seed_demo_tournaments(session)
    yield


app = FastAPI(
    title="TCG App API",
    description="API REST para torneos y autenticación de TCG App.",
    version="1.0.0",
    lifespan=lifespan,
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=settings.cors_origins,
    allow_credentials=False,
    allow_methods=["GET", "POST", "PUT", "DELETE", "OPTIONS"],
    allow_headers=["Authorization", "Content-Type"],
)

app.include_router(api_router)


@app.get("/api/v1/health", tags=["Sistema"], summary="Estado de la API")
def health():
    return {"status": "ok", "service": "tcgapp-api", "version": "1.0.0"}
