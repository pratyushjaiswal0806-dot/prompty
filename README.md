# PromptCompiler (Phase 1–2)

Foundation monorepo for the PromptCompiler platform. Phase 1 adds the FastAPI service and dashboard shell. Phase 2 adds tenant data models, API-key auth, and organization settings.

## Structure

- `apps/api`: FastAPI service with `/health` and `/v1` endpoints
- `apps/web`: Next.js dashboard shell + settings page
- `infra`: Docker Compose for Postgres and Redis

## Infra (Postgres + Redis)

```bash
docker compose -f infra/compose.yaml up -d
```

## API

```bash
cd apps/api
python -m venv .venv
.venv\Scripts\activate
pip install -r requirements.txt -r requirements-dev.txt
copy .env.example .env
uvicorn app.main:app --reload --host 0.0.0.0 --port 8000
```

### API migrations & seed (Phase 2)

```bash
cd apps/api
alembic upgrade head
python -m app.scripts.seed_dev
```

Copy the printed key into `apps/web/.env.local` as `NEXT_PUBLIC_DEV_API_KEY`.

### API lint & test

```bash
python -m ruff check app tests
python -m pytest
```

## Web

```bash
cd apps/web
npm install
copy .env.example .env.local
npm run dev
```

### Web lint

```bash
npm run lint
```

## Environment examples

- `apps/api/.env.example` (prefix `PC_`, includes `PC_API_KEY_PEPPER`)
- `apps/web/.env.example` (`NEXT_PUBLIC_API_BASE_URL`, `NEXT_PUBLIC_DEV_API_KEY`)
