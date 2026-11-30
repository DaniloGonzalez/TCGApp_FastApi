# TCG App API

Backend REST de TCG App, implementado con FastAPI, SQLModel y SQLite. Provee lectura pública de torneos, CRUD de administrador y autenticación JWT con roles `admin` y `jugador`.

## Requisitos

- Python 3.12 o superior.
- `pip`.

## Instalación y ejecución

Desde `backend/`:

```bash
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
cp .env.example .env
```

Edita `.env` y cambia `JWT_SECRET_KEY` por una cadena aleatoria de al menos 32 caracteres. Luego inicia:

```bash
uvicorn app.main:app --reload
```

La API queda disponible en `http://127.0.0.1:8000`. La base `tcgapp.db` se crea en la carpeta desde donde se inicia Uvicorn. El arranque crea tres torneos de ejemplo si la tabla está vacía y las cuentas demo si `SEED_DEMO_USERS=true`. El seed no sobrescribe cambios existentes.

Documentación interactiva:

- Swagger: `http://127.0.0.1:8000/docs`
- ReDoc: `http://127.0.0.1:8000/redoc`
- Health: `http://127.0.0.1:8000/api/v1/health`

## Cuentas locales de demostración

- Admin: `admin@tcgapp.cl` / `admin123`
- Jugador: `user@tcgapp.cl` / `user123`

Estas cuentas son solo para desarrollo/evaluación. No uses esas contraseñas en un despliegue real.

## Configuración

| Variable | Uso |
| --- | --- |
| `APP_ENV` | Entorno, por defecto `development` |
| `DATABASE_URL` | URL SQLAlchemy; SQLite por defecto |
| `JWT_SECRET_KEY` | Secreto de firma, mínimo 32 caracteres |
| `JWT_ACCESS_TOKEN_EXPIRE_MINUTES` | Expiración del access token |
| `CORS_ORIGINS` | Lista JSON de orígenes autorizados |
| `SEED_DEMO_USERS` | Crear cuentas demo al iniciar |

## Endpoints principales

Todos los endpoints están versionados bajo `/api/v1`.

| Método | Ruta | Acceso |
| --- | --- | --- |
| `GET` | `/health` | Público |
| `POST` | `/auth/register` | Público, registra jugador |
| `POST` | `/auth/login` | Público, devuelve JWT |
| `GET` | `/auth/me` | JWT |
| `GET` | `/torneos` | Público; acepta `nombre`, `juego`, `estado`, `limit`, `offset` |
| `GET` | `/torneos/{id}` | Público |
| `POST` | `/torneos` | Admin |
| `PUT` | `/torneos/{id}` | Admin |
| `DELETE` | `/torneos/{id}` | Admin |

El login acepta JSON:

```json
{"email":"admin@tcgapp.cl","password":"admin123"}
```

La fecha de torneo usa `YYYY-MM-DD`. Las lecturas públicas responden un objeto con `items`, `total`, `limit` y `offset`. Las rutas protegidas esperan `Authorization: Bearer <access_token>`.

## Seguridad y limitaciones

- Las contraseñas se almacenan mediante hash Argon2; la API nunca devuelve el hash.
- Los registros públicos reciben siempre el rol `jugador`; no se acepta asignar rol desde el cuerpo.
- Solo admin puede modificar torneos; la protección se aplica en backend.
- El logout elimina el token en el cliente; el JWT emitido permanece válido hasta expirar.
- La lista de ranking todavía es estática en el frontend. Esta API no maneja inscripciones ni resultados.
- Para otro frontend/puerto, configura `CORS_ORIGINS` en `.env` como arreglo JSON, por ejemplo `["http://localhost:5173"]`.

## Colección Postman

Importa `postman/TCGApp_API.postman_collection.json`. Define `base_url` como `http://127.0.0.1:8000/api/v1`. Ejecuta login para establecer `access_token`; las solicitudes protegidas usan esa variable. La colección incluye operaciones administrativas y comprobaciones de permisos.
