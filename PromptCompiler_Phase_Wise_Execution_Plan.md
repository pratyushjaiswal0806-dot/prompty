# PromptCompiler Complete Phase-Wise Execution Plan

Source documents analyzed:

- `PromptCompiler_PRD.md`
- `PromptCompiler_TRD.md`

Planning principle: build an MVP-first system that becomes useful before it becomes broad. The first usable product is **context observability + safe lossless compaction**. Advanced summarization, semantic cache, LLM-as-judge evaluation, SDK/proxy, and enterprise controls are later phases.

Recommended repo shape:

```text
promptcompiler/
  apps/
    api/                 # FastAPI backend
    web/                 # Next.js dashboard
  packages/
    sdk-python/          # Python SDK, added later
  infra/
    docker-compose.yml
    clickhouse/
    postgres/
  docs/
    prd.md
    trd.md
    execution-plan.md
  scripts/
  tests/
```

# Phase 1 — Project Foundation and Local Development Environment

## Goal
Create a clean monorepo with a working backend health endpoint, frontend shell, local Docker services, environment configuration, lint/test commands, and basic CI structure. This phase proves the project can run locally end-to-end without implementing product logic yet.

## Features Included
- Monorepo folder structure.
- FastAPI backend app with `/health`.
- Next.js dashboard shell with a simple landing/dashboard page.
- Docker Compose for PostgreSQL and Redis.
- `.env.example` files for backend and frontend.
- Basic backend and frontend test commands.
- Basic code style and formatting setup.
- Git ignore rules and README setup.

## Features NOT Included Yet
- Authentication.
- Prompt analysis.
- Tokenizers.
- Compression.
- Database schema beyond connectivity check.
- ClickHouse telemetry.
- AI/ML embeddings.
- SDK/proxy.
- Production deployment.

## Backend Tasks
1. Create `apps/api` Python project.
2. Add FastAPI application factory.
3. Add `/health` endpoint returning service name, status, version, and environment.
4. Add settings loader using environment variables.
5. Add structured logging baseline.
6. Add pytest setup with one health endpoint test.
7. Add database connectivity utility but do not build schemas yet.

## Frontend Tasks
1. Create `apps/web` Next.js project.
2. Add dashboard shell with top navigation and placeholder cards.
3. Add API base URL configuration.
4. Add health check display that calls backend `/health`.
5. Add responsive layout for desktop and mobile.
6. Add basic frontend linting.

## Database Tasks
- Add PostgreSQL container only.
- Add Redis container only.
- Do not create business tables yet.
- Add a simple backend startup connectivity check if `DATABASE_URL` is present.

## Infrastructure / DevOps Tasks
- Add `infra/docker-compose.yml` with `postgres` and `redis`.
- Add `.env.example` files.
- Add root `README.md` with local run instructions.
- Add CI placeholder workflow for lint/test.
- Add pinned versions where practical.

## AI/ML Tasks (if applicable)
- None. Avoid AI/ML work in this phase.

## Manual Development Steps
1. Create a new git branch:

```bash
git checkout -b codex/phase-1-foundation
```

2. Create folders:

```bash
mkdir -p apps/api apps/web infra docs scripts tests packages
```

3. Backend setup:

```bash
cd apps/api
python -m venv .venv
.venv\Scripts\activate
pip install fastapi uvicorn pydantic-settings pytest httpx ruff
pip freeze > requirements.txt
```

4. Frontend setup:

```bash
cd ../../apps
npx create-next-app@latest web --ts --eslint --app --src-dir --no-tailwind
cd web
npm install
```

5. Add Tailwind if the chosen Next.js command did not include it:

```bash
npm install -D tailwindcss postcss autoprefixer
npx tailwindcss init -p
```

6. Docker services:

```bash
cd ../../infra
docker compose up -d postgres redis
```

7. Example root environment:

```env
PROMPTCOMPILER_ENV=development
API_HOST=127.0.0.1
API_PORT=8000
DATABASE_URL=postgresql+psycopg://promptcompiler:promptcompiler@localhost:5432/promptcompiler
REDIS_URL=redis://localhost:6379/0
NEXT_PUBLIC_API_BASE_URL=http://localhost:8000
```

8. Run backend:

```bash
cd apps/api
.venv\Scripts\activate
uvicorn app.main:app --reload --host 127.0.0.1 --port 8000
```

9. Run frontend:

```bash
cd apps/web
npm run dev
```

10. Verify:

```bash
curl http://127.0.0.1:8000/health
```

11. Commit:

```bash
git add .
git commit -m "Phase 1 foundation"
```

## Prompt for AI Development
```text
You are implementing Phase 1 of PromptCompiler.

Context:
PromptCompiler is an LLM context optimization and observability platform. In this phase, do not implement product logic. Build only the project foundation.

Requirements:
- Create a clean monorepo with apps/api and apps/web.
- Backend: FastAPI with /health, environment settings, structured logging, pytest health test.
- Frontend: Next.js dashboard shell that calls /health and renders a responsive status page.
- Infra: Docker Compose for PostgreSQL and Redis.
- Add .env.example files, README instructions, and basic lint/test commands.

Constraints:
- Do not add prompt analysis, auth, tokenizers, compression, embeddings, or dashboards beyond the shell.
- Keep code modular and production-oriented.
- Use clear folder boundaries.
- Add comments only where useful.
- Avoid breaking future phases.

Output:
Provide file-by-file implementation, commands to run, and explain any assumptions.
```

## Expected Deliverables
- `apps/api` FastAPI service.
- `apps/web` Next.js app.
- `infra/docker-compose.yml`.
- `.env.example` files.
- Root `README.md`.
- Health endpoint test.
- Working local backend and frontend.

## Manual Testing Checklist
- Functional tests:
  - `/health` returns `200`.
  - Frontend loads without console errors.
  - Frontend displays backend health status.
- Edge cases:
  - Backend starts without database if DB check is optional.
  - Frontend handles backend unavailable state gracefully.
- UI tests:
  - Page works on desktop width.
  - Page works on mobile width.
  - Text does not overflow.
- API tests:
  - `curl /health` returns JSON.
  - Invalid route returns standard `404`.
- Auth tests:
  - None.
- Database verification:
  - `docker compose ps` shows PostgreSQL running.
  - Redis container is running.
- Performance sanity:
  - `/health` returns under 100 ms locally.
- Failure handling:
  - Stop backend and confirm frontend shows unavailable status.
- Security sanity:
  - `.env` is ignored by git.
  - No API keys are committed.

## Exit Criteria
- Backend and frontend run locally.
- Docker services start reliably.
- Health endpoint test passes.
- README lets a new developer start the project.
- No product-specific complexity has been added prematurely.

## Common Failure Points
- Mixing frontend/backend environment variables.
- Hardcoding localhost URLs.
- Forgetting `.env` in `.gitignore`.
- Creating product schemas too early.
- Not pinning enough dependency versions.

# Phase 2 — Core Data Model, Auth Boundary, and Organization Settings

## Goal
Add the minimal data foundation required for a multi-tenant API product: organizations, users, projects, API keys, settings, and request trace shells. Build API-key authentication for backend APIs. Keep dashboard auth simple for development; full Supabase Auth/RBAC comes later.

## Features Included
- PostgreSQL migrations.
- Organization, user, project, API key, and settings tables.
- Hashed API key creation and verification.
- API key scopes: `analyze`, `compile`, `admin`, `read_metrics`.
- Seed script for a local organization, project, and API key.
- Protected backend route example.
- Basic settings page in dashboard.

## Features NOT Included Yet
- Supabase Auth UI.
- Billing.
- Full RBAC.
- Prompt analysis.
- Compression.
- Raw prompt storage.
- ClickHouse.
- Audit log.

## Backend Tasks
1. Add SQLAlchemy or SQLModel models.
2. Add Alembic migrations.
3. Implement tables:
   - `organizations`
   - `users`
   - `projects`
   - `api_keys`
   - `organization_settings`
   - `request_traces` shell
4. Add API key hashing using SHA-256 or Argon2/bcrypt plus prefix lookup.
5. Add auth dependency that extracts `Authorization: Bearer`.
6. Add scope enforcement dependency.
7. Add endpoints:
   - `GET /v1/me`
   - `GET /v1/org/settings`
   - `PATCH /v1/org/settings`
   - `POST /v1/admin/api-keys`
8. Add seed command that prints one local API key once.
9. Add backend tests for auth success/failure.

## Frontend Tasks
1. Add settings page shell.
2. Add simple API key entry in local storage for development.
3. Show organization settings from API.
4. Allow editing non-dangerous settings:
   - default compression mode
   - default target token budget
   - pinned token cap ratio
   - cache enabled flag
5. Add clear warning that production auth is not implemented yet.

## Database Tasks
Schemas:

- `organizations(id, name, plan, billing_status, created_at, updated_at)`
- `users(id, organization_id, email, role, created_at, updated_at)`
- `projects(id, organization_id, name, default_provider, default_model, created_at, updated_at)`
- `api_keys(id, organization_id, project_id, key_prefix, key_hash, name, scopes, last_used_at, revoked_at, created_at)`
- `organization_settings(organization_id, default_compression_mode, default_target_token_budget, pinned_token_cap_ratio, zero_retention_enabled, layer2_eval_enabled, layer2_sample_rate, cache_enabled, policy_version, updated_at)`
- `request_traces(id, organization_id, project_id, provider, model, mode, original_token_count, optimized_token_count, cache_status, evaluation_status, zero_retention, created_at)`

Indexes:

- `api_keys.key_prefix`
- `projects.organization_id`
- `request_traces.organization_id, created_at`
- `request_traces.project_id, created_at`

## Infrastructure / DevOps Tasks
- Add Alembic migration command.
- Add seed command.
- Add `PROMPTCOMPILER_API_KEY_PEPPER` or encryption secret if using keyed hash.
- Add test database strategy.

## AI/ML Tasks (if applicable)
- None. Still no tokenizer or embeddings.

## Manual Development Steps
1. Install backend dependencies:

```bash
cd apps/api
.venv\Scripts\activate
pip install sqlalchemy alembic psycopg[binary] passlib[bcrypt] python-dotenv
pip freeze > requirements.txt
```

2. Start local services:

```bash
cd infra
docker compose up -d postgres redis
```

3. Initialize migrations:

```bash
cd apps/api
alembic init migrations
```

4. Configure `alembic.ini` to read `DATABASE_URL`.

5. Create and apply migration:

```bash
alembic revision --autogenerate -m "core tenant and auth tables"
alembic upgrade head
```

6. Seed local data:

```bash
python -m app.scripts.seed_dev
```

7. Copy generated API key into `.env.local` for frontend:

```env
NEXT_PUBLIC_DEV_API_KEY=pc_dev_xxx
```

8. Test protected endpoint:

```bash
curl -H "Authorization: Bearer pc_dev_xxx" http://127.0.0.1:8000/v1/me
```

9. Git workflow:

```bash
git checkout -b codex/phase-2-core-data-auth
git add .
git commit -m "Phase 2 core data model and API key auth"
```

## Prompt for AI Development
```text
Implement Phase 2 of PromptCompiler.

Context:
The foundation exists: FastAPI backend, Next.js frontend, PostgreSQL and Redis Docker services. This phase adds tenant data, API-key auth, project/settings models, and a basic dashboard settings screen.

Requirements:
- Add SQLAlchemy/SQLModel models and Alembic migrations.
- Implement organizations, users, projects, api_keys, organization_settings, request_traces shell.
- API keys must be hashed at rest and scoped.
- Add auth dependencies and protected endpoints.
- Add seed script that creates local org/project/admin key and prints the raw key once.
- Add frontend settings page using a dev API key.

Constraints:
- Do not implement prompt analysis or compression yet.
- Do not store raw prompts.
- Keep auth modular so Supabase/RBAC can replace or extend it later.
- Write tests for API key success, missing key, invalid key, revoked key, insufficient scope.
- Avoid breaking Phase 1 health endpoint.

Deliver file-by-file changes with clean architecture and comments only where helpful.
```

## Expected Deliverables
- Core tenant schema migrations.
- API-key auth middleware/dependencies.
- Seed script.
- Protected `/v1/me`.
- Settings endpoints.
- Dashboard settings page.
- Tests for auth.

## Manual Testing Checklist
- Functional tests:
  - Seed script creates organization/project/API key.
  - `/v1/me` returns org/project info.
  - Settings can be read and updated.
- Edge cases:
  - Missing API key returns `401`.
  - Invalid key returns `401`.
  - Revoked key returns `401`.
  - Wrong scope returns `403`.
- UI tests:
  - Settings page loads with valid dev key.
  - Settings page shows auth error with invalid key.
  - Mobile settings layout remains readable.
- API tests:
  - `PATCH /v1/org/settings` increments `policy_version`.
  - Invalid pinned cap ratio is rejected.
- Auth tests:
  - Key hash is not reversible.
  - Raw key is never stored.
- Database verification:
  - Tables exist.
  - Indexes exist.
  - `last_used_at` updates on auth.
- Performance sanity:
  - Auth lookup is indexed by prefix.
- Failure handling:
  - DB unavailable returns controlled service error.
- Security sanity:
  - API keys are not logged.
  - Settings cannot be accessed across organizations.

## Exit Criteria
- Multi-tenant data model exists.
- Backend APIs are protected by API-key auth.
- Local seed flow is documented.
- Dashboard can read/update settings.
- Tests pass.

## Common Failure Points
- Storing full raw API keys.
- Not scoping settings by organization.
- Forgetting `policy_version` increments.
- Letting frontend require production auth too early.
- Building billing/RBAC prematurely.

# Phase 3 — Prompt Analysis MVP

## Goal
Build the first real product milestone: analyze prompts without modifying them. The system should accept provider/model/messages, parse components, detect `@pin`, count tokens, estimate cost, enforce basic validation, persist request traces, and show results in the dashboard.

## Features Included
- `POST /v1/analyze`.
- Provider/model request schema.
- Canonical internal message format.
- Segment parser for system/user/assistant/tool/RAG.
- `@pin` detection.
- OpenAI tokenizer adapter using `tiktoken`.
- Fallback approximate tokenizer with warning.
- Token count by component.
- Basic cost estimate using configurable pricing table.
- Request trace persistence.
- Analyze UI form and result display.

## Features NOT Included Yet
- Compile/optimization.
- Duplicate removal.
- Pinned budget rejection.
- Anthropic/Gemini exact tokenizer.
- Embeddings.
- Heatmap overlays beyond component-level highlighting.
- ClickHouse.
- Zero-retention enforcement.

## Backend Tasks
1. Define Pydantic request/response models for `/v1/analyze`.
2. Build canonical message representation.
3. Implement segment parser:
   - role
   - type
   - text
   - source id
   - is pinned
   - metadata
4. Implement `@pin` detection in raw text and structured metadata.
5. Add tokenizer router interface.
6. Add OpenAI/tiktoken adapter.
7. Add approximate fallback tokenizer.
8. Add pricing config table/file.
9. Persist `request_traces` and `prompt_components`.
10. Add tests for segmentation and token counts.

## Frontend Tasks
1. Add Analyze page.
2. Add provider/model selector.
3. Add message JSON/text input.
4. Add target token budget input.
5. Show total tokens, cost estimate, pinned tokens, and component table.
6. Show warnings for fallback tokenizer.
7. Add copyable trace ID.
8. Add mobile-friendly result layout.

## Database Tasks
Add `prompt_components`:

- `id`
- `trace_id`
- `component_type`
- `role`
- `token_count`
- `cost_estimate`
- `is_pinned`
- `source_id`
- `created_at`

Add indexes:

- `prompt_components.trace_id`
- `request_traces.created_at`

## Infrastructure / DevOps Tasks
- Add tokenizer dependency.
- Add pricing config by environment.
- Add sample prompt fixtures.
- Add API contract tests in CI.

## AI/ML Tasks (if applicable)
- Tokenization only.
- Do not add embeddings or summarization.

## Manual Development Steps
1. Install tokenizer:

```bash
cd apps/api
.venv\Scripts\activate
pip install tiktoken
pip freeze > requirements.txt
```

2. Add migration:

```bash
alembic revision --autogenerate -m "add prompt components"
alembic upgrade head
```

3. Add sample payload file:

```text
apps/api/tests/fixtures/support_session_analyze.json
```

4. Run backend:

```bash
uvicorn app.main:app --reload --port 8000
```

5. Test analyze:

```bash
curl -X POST http://127.0.0.1:8000/v1/analyze ^
  -H "Authorization: Bearer pc_dev_xxx" ^
  -H "Content-Type: application/json" ^
  -d @apps/api/tests/fixtures/support_session_analyze.json
```

6. Run frontend and test form:

```bash
cd apps/web
npm run dev
```

7. Git:

```bash
git checkout -b codex/phase-3-analysis-mvp
git add .
git commit -m "Phase 3 prompt analysis MVP"
```

## Prompt for AI Development
```text
Implement Phase 3 of PromptCompiler: Prompt Analysis MVP.

Context:
Existing app has FastAPI, Next.js, PostgreSQL, Redis, API-key auth, org/project/settings. Build /v1/analyze only. It must not modify prompts.

Backend requirements:
- Pydantic schemas for provider, model, messages, rag_chunks, tools, session_id, target_token_budget.
- Canonical internal segment model.
- Segment parser for system/user/assistant/tool/rag/schema-like components.
- Detect @pin in text and metadata.
- Tokenizer router with OpenAI tiktoken adapter and safe approximate fallback.
- Pricing config for input cost estimation.
- Persist request_traces and prompt_components.
- Return total tokens, component counts, pinned tokens, budget utilization, warnings, trace_id.
- Tests for parser, pin detection, tokenizer router, auth, and endpoint response.

Frontend requirements:
- Analyze page with provider/model/message input.
- Results table with component type, tokens, cost, pinned status.
- Warnings and trace ID display.
- Responsive UI.

Constraints:
- Do not implement compression, dry-run, embeddings, cache, evaluation, or ClickHouse.
- Do not store raw prompt text unless an explicit development-only flag is enabled.
- Keep code modular and future-safe.
- Avoid breaking existing auth/settings features.
```

## Expected Deliverables
- Working `/v1/analyze`.
- Segment parser.
- Tokenizer router.
- Component token/cost response.
- Persisted trace and components.
- Analyze dashboard page.
- Tests and fixtures.

## Manual Testing Checklist
- Functional tests:
  - Analyze simple chat prompt.
  - Analyze prompt with `@pin`.
  - Analyze prompt with RAG chunks.
  - Analyze prompt with tool output.
- Edge cases:
  - Empty messages rejected.
  - Unsupported provider returns clean error.
  - Unknown model uses fallback with warning.
  - Huge prompt returns controlled validation response.
- UI tests:
  - JSON input validation message appears.
  - Component table fits on mobile.
  - Pinned components are visibly marked.
- API tests:
  - Missing auth fails.
  - Analyze scope works.
  - Compile-only scope fails.
- Auth tests:
  - Cross-org traces are not visible.
- Database verification:
  - `request_traces` row created.
  - `prompt_components` rows created.
  - No raw prompt stored by default.
- Performance sanity:
  - 8k-token prompt analyzes under 500 ms locally.
- Failure handling:
  - Bad JSON returns `422`.
  - Tokenizer exception falls back or returns controlled error.
- Security sanity:
  - Prompt content is not logged.

## Exit Criteria
- Developers can paste a prompt and see token/cost breakdown.
- Trace/component data persists correctly.
- Tests cover parser and tokenization.
- No prompt modification occurs.

## Common Failure Points
- Treating all content as one text block.
- Incorrect `@pin` detection.
- Logging full prompts.
- Overpromising token accuracy for unsupported providers.
- Storing raw prompt text without policy.

# Phase 4 — Safe Compile MVP: Dry Run, Pinned Policy, and Lossless Dedupe

## Goal
Implement the first optimization path: safe, low-risk, explainable lossless compaction. The phase adds `/v1/compile`, dry-run transformation plans, duplicate removal, pinned budget enforcement, and original-vs-optimized diff UI.

## Features Included
- `POST /v1/compile`.
- `dry_run=true` returns plan only.
- Lossless mode.
- Exact duplicate removal.
- Near-exact duplicate detection using normalized hashes.
- Repeated tool-output collapse.
- `@pin` exact preservation.
- Default pinned cap: 25% of target token budget.
- HTTP `413` when pinned content exceeds cap.
- Transformation plan persistence.
- Diff UI.

## Features NOT Included Yet
- LLM summarization.
- Balanced/aggressive modes.
- Embeddings.
- RAG semantic pruning.
- Session compaction.
- Semantic cache.
- Layer 1/Layer 2 evaluation.

## Backend Tasks
1. Add compile request/response schemas.
2. Reuse analyzer pipeline internally.
3. Implement pinned budget enforcement.
4. Implement lossless dedupe engine:
   - exact text duplicate
   - normalized whitespace duplicate
   - repeated JSON tool result duplicate
5. Implement transformation plan:
   - action type
   - affected segment IDs
   - reason
   - before/after token estimate
6. Implement payload reconstruction for OpenAI-like messages.
7. Persist `transformations`.
8. Return optimized payload when not dry run.
9. Add tests for `@pin`, 413, duplicate removal, and reconstruction.

## Frontend Tasks
1. Add Compile page or extend Analyze page with compile mode.
2. Add dry-run toggle.
3. Add compression mode selector with only `lossless` enabled.
4. Add transformation plan view.
5. Add side-by-side original vs optimized text/message diff.
6. Add pinned budget warning.
7. Add "copy optimized payload" button.

## Database Tasks
Add `transformations`:

- `id`
- `trace_id`
- `action_type`
- `affected_component_ids`
- `reason`
- `tokens_before`
- `tokens_after`
- `risk_level`
- `created_at`

Update `request_traces` with:

- `original_token_count`
- `optimized_token_count`
- `token_reduction_percent`
- `mode`

## Infrastructure / DevOps Tasks
- Add fixtures with duplicate tool outputs.
- Add test payload for pinned over-budget error.
- Keep Redis unused except existing service.

## AI/ML Tasks (if applicable)
- None. Lossless algorithms only.

## Manual Development Steps
1. Create branch:

```bash
git checkout -b codex/phase-4-lossless-compile
```

2. Add migration:

```bash
cd apps/api
alembic revision --autogenerate -m "add compile transformations"
alembic upgrade head
```

3. Add fixtures:

```text
apps/api/tests/fixtures/duplicate_tool_outputs.json
apps/api/tests/fixtures/pinned_budget_exceeded.json
```

4. Test dry run:

```bash
curl -X POST http://127.0.0.1:8000/v1/compile ^
  -H "Authorization: Bearer pc_dev_xxx" ^
  -H "Content-Type: application/json" ^
  -d @apps/api/tests/fixtures/duplicate_tool_outputs.json
```

5. Test pinned cap:

```bash
curl -X POST http://127.0.0.1:8000/v1/compile ^
  -H "Authorization: Bearer pc_dev_xxx" ^
  -H "Content-Type: application/json" ^
  -d @apps/api/tests/fixtures/pinned_budget_exceeded.json
```

6. Confirm `413` error details include pinned token count and allowed token count.

7. Commit:

```bash
git add .
git commit -m "Phase 4 safe lossless compile MVP"
```

## Prompt for AI Development
```text
Implement Phase 4 of PromptCompiler: Safe Compile MVP.

Context:
The project already has auth, settings, /v1/analyze, segment parser, tokenizer router, request traces, and dashboard analyze page. Add /v1/compile with lossless mode only.

Backend requirements:
- Add compile schemas and endpoint.
- Support dry_run=true to return transformation plan without modifying payload.
- Enforce @pin preservation exactly.
- Enforce default pinned budget cap from org settings; return HTTP 413 when exceeded.
- Implement lossless duplicate removal for exact duplicate segments, normalized duplicate text, and repeated JSON tool results.
- Persist transformations.
- Reconstruct OpenAI-style messages after optimization.
- Return original/optimized tokens, token reduction, transformations, warnings, optimized_messages.

Frontend requirements:
- Add compile UI with dry-run toggle and lossless mode.
- Show transformation plan, token savings, pinned budget status.
- Show side-by-side original vs optimized diff.
- Add copy optimized payload.

Constraints:
- Do not add summarization, embeddings, cache, sessions, RAG semantic pruning, or evaluation.
- Do not alter pinned content.
- Do not store raw prompts unless development flag allows it.
- Maintain clean architecture and tests.
```

## Expected Deliverables
- `/v1/compile` endpoint.
- Lossless dedupe engine.
- Pinned cap enforcement.
- 413 error behavior.
- Transformation persistence.
- Compile UI with dry run and diff.
- Tests for safe compaction.

## Manual Testing Checklist
- Functional tests:
  - Dry run returns plan only.
  - Compile returns optimized payload.
  - Duplicate tool result removed.
  - Pinned text preserved exactly.
- Edge cases:
  - All content pinned and under cap: no compression.
  - Pinned content over cap: `413`.
  - Duplicate content with different IDs: do not remove if entity fingerprints differ.
  - Empty optimized payload must never happen.
- UI tests:
  - Diff view is readable.
  - Pinned warnings show.
  - Copy optimized payload works.
  - Mobile diff stacks vertically.
- API tests:
  - `compile` scope required.
  - Invalid mode returns clear error.
- Database verification:
  - Transformation rows created.
  - Trace token counts updated.
- Performance sanity:
  - Lossless compile under 300 ms for 8k tokens locally.
- Failure handling:
  - Malformed JSON tool output falls back to text duplicate logic.
- Security sanity:
  - Error responses do not echo raw prompt.

## Exit Criteria
- First optimization milestone works.
- Dry-run can explain every transformation.
- Pinned policy is enforced.
- Lossless compile is safe enough to demo.

## Common Failure Points
- Accidentally modifying pinned text.
- Removing similar but not identical legal/security content.
- Returning 200 instead of 413 for pinned abuse.
- Not reconstructing provider payload order correctly.
- Diff UI becoming unreadable on mobile.

# Phase 5 — Observability Dashboard and Telemetry

## Goal
Make PromptCompiler useful as a developer observability tool. Add trace list/detail pages, aggregate metrics, component heatmap metadata, charts, and ClickHouse telemetry. This phase turns earlier APIs into a browsable product experience.

## Features Included
- Request trace list page.
- Trace detail page.
- Component token breakdown charts.
- Basic prompt heatmap by component risk/waste.
- Metrics endpoint.
- ClickHouse telemetry writes.
- Token/cost/savings dashboard.
- Cache/evaluation placeholders but no real cache/eval yet.

## Features NOT Included Yet
- Token-level heatmap overlay.
- Real semantic relevance scoring.
- Semantic cache.
- Evaluation pipeline.
- Session timeline.
- Production OpenTelemetry.

## Backend Tasks
1. Add ClickHouse client.
2. Add telemetry abstraction that can write to Postgres in dev fallback and ClickHouse when enabled.
3. Add `request_metrics` write on analyze and compile.
4. Add `component_metrics` write for components.
5. Add `GET /v1/requests`.
6. Add `GET /v1/requests/{trace_id}`.
7. Add `GET /v1/metrics`.
8. Add component heatmap score:
   - high token count + not pinned = higher waste score
   - pinned = protected
   - duplicate removed = red/yellow
9. Add tests for org scoping.

## Frontend Tasks
1. Add Overview dashboard.
2. Add Request Traces page.
3. Add Trace Detail page.
4. Add charts:
   - tokens by component
   - original vs optimized tokens
   - estimated cost before/after
5. Add heatmap band visualization.
6. Add filters:
   - date range
   - provider
   - model
   - mode
7. Add empty states and error states.

## Database Tasks
- Keep relational request metadata in Postgres.
- Add ClickHouse tables:
  - `request_metrics`
  - `component_metrics`
- Add migration/init SQL under `infra/clickhouse`.

## Infrastructure / DevOps Tasks
1. Add ClickHouse service to Docker Compose.
2. Add ClickHouse init script.
3. Add environment variables:

```env
CLICKHOUSE_URL=http://localhost:8123
CLICKHOUSE_USER=default
CLICKHOUSE_PASSWORD=
TELEMETRY_BACKEND=clickhouse
```

4. Add telemetry health check.

## AI/ML Tasks (if applicable)
- None. Heatmap is heuristic only in this phase.

## Manual Development Steps
1. Create branch:

```bash
git checkout -b codex/phase-5-observability-telemetry
```

2. Update Docker Compose:

```bash
cd infra
docker compose up -d postgres redis clickhouse
```

3. Install backend dependency:

```bash
cd apps/api
pip install clickhouse-connect
pip freeze > requirements.txt
```

4. Initialize ClickHouse:

```bash
docker exec -it promptcompiler-clickhouse clickhouse-client
```

5. Run tests:

```bash
pytest
```

6. Generate sample traces by calling `/v1/analyze` and `/v1/compile`.

7. Open dashboard:

```bash
cd apps/web
npm run dev
```

8. Verify trace pages.

9. Commit:

```bash
git add .
git commit -m "Phase 5 observability dashboard and telemetry"
```

## Prompt for AI Development
```text
Implement Phase 5 of PromptCompiler: Observability Dashboard and Telemetry.

Context:
Analyze and lossless compile already work. Add trace browsing, metrics, charts, basic heatmap, and ClickHouse telemetry.

Backend requirements:
- Add ClickHouse optional telemetry layer with Postgres fallback.
- Write request_metrics and component_metrics after analyze/compile.
- Add GET /v1/requests, GET /v1/requests/{trace_id}, GET /v1/metrics.
- Enforce organization scoping.
- Add basic heuristic heatmap metadata.

Frontend requirements:
- Overview page with cards for requests, tokens saved, cost saved, average reduction.
- Requests list with filters.
- Trace detail page with component breakdown, transformations, heatmap band, cost/tokens.
- Responsive charts.

Constraints:
- Do not implement embeddings, semantic cache, LLM evaluation, sessions, or RAG pruning.
- Do not expose raw prompt text by default.
- Telemetry failures must not break analyze/compile.
- Keep charts readable and avoid overdesigned UI.
```

## Expected Deliverables
- ClickHouse local setup.
- Metrics endpoints.
- Trace list/detail UI.
- Overview dashboard.
- Component heatmap metadata.
- Telemetry tests.

## Manual Testing Checklist
- Functional tests:
  - Analyze creates trace visible in UI.
  - Compile creates trace with savings.
  - Metrics update after multiple calls.
- Edge cases:
  - No traces: empty state.
  - ClickHouse down: API still works with warning/fallback.
  - Unknown trace ID: `404`.
- UI tests:
  - Charts render on desktop.
  - Charts render on mobile.
  - Filters work.
  - Long model names do not overflow.
- API tests:
  - Trace list is org-scoped.
  - Metrics date filters work.
- Auth tests:
  - Read metrics scope required.
- Database verification:
  - ClickHouse tables receive rows.
  - Postgres trace row matches ClickHouse trace ID.
- Performance sanity:
  - Telemetry write does not add major latency.
- Failure handling:
  - Metrics endpoint handles empty ClickHouse gracefully.
- Security sanity:
  - Raw prompts do not appear in telemetry.

## Exit Criteria
- The product is useful for token observability.
- Developers can browse requests and understand savings.
- Telemetry is non-blocking.
- Dashboard is stable and responsive.

## Common Failure Points
- Making ClickHouse a hard dependency for request path.
- Leaking raw prompts into telemetry.
- Bad dashboard performance from loading too much data.
- Missing org scoping on traces.

# Phase 6 — Session Management and Tool Output Compaction

## Goal
Support long-running conversations and agents. Track session history, append turns, detect when a session crosses 70% of its token budget, compact repeated tool outputs, and replace old low-value content with safe extractive summaries.

## Features Included
- `POST /v1/sessions`.
- `POST /v1/sessions/{session_id}/append`.
- `GET /v1/sessions/{session_id}`.
- Session token tracking.
- Redis session locks.
- 70% budget threshold trigger.
- Tool-output JSON parsing.
- Repeated tool output compaction.
- Extractive summary segment for old logs/history.
- Session timeline UI.

## Features NOT Included Yet
- LLM-generated summaries.
- Embedding-based query relevance.
- RAG optimization.
- Semantic cache.
- Layer 2 evaluation.
- Multi-user collaboration in same session.

## Backend Tasks
1. Add session models and endpoints.
2. Add session event/turn storage.
3. Add Redis lock around append/compact.
4. Count full session tokens on append.
5. Trigger compaction at `0.70 * target_token_budget`.
6. Implement simple compaction candidates:
   - repeated tool outputs
   - old assistant messages
   - verbose logs
7. Implement extractive summary:
   - preserve IDs
   - preserve dates
   - preserve error codes
   - preserve file paths
8. Add tests for threshold and locking.

## Frontend Tasks
1. Add Sessions page.
2. Add Session Detail timeline.
3. Show token growth over time.
4. Show compaction event markers.
5. Show before/after tokens after compaction.
6. Show preserved entities list.

## Database Tasks
Add:

- `sessions`
- `session_events`
- `session_summaries`

Indexes:

- `sessions.organization_id, updated_at`
- `session_events.session_id, turn_index`
- `session_summaries.session_id`

## Infrastructure / DevOps Tasks
- Ensure Redis locks have TTL.
- Add tests that simulate concurrent appends.
- Add env:

```env
SESSION_LOCK_TTL_SECONDS=30
DEFAULT_SESSION_TARGET_BUDGET=12000
```

## AI/ML Tasks (if applicable)
- No LLM summarization.
- Entity extraction can use regex only for now.

## Manual Development Steps
1. Create branch:

```bash
git checkout -b codex/phase-6-session-management
```

2. Add migration:

```bash
cd apps/api
alembic revision --autogenerate -m "add sessions and session events"
alembic upgrade head
```

3. Ensure Redis is running:

```bash
cd infra
docker compose up -d redis
```

4. Create session:

```bash
curl -X POST http://127.0.0.1:8000/v1/sessions ^
  -H "Authorization: Bearer pc_dev_xxx" ^
  -H "Content-Type: application/json" ^
  -d "{\"provider\":\"openai\",\"model\":\"gpt-4o-mini\",\"target_token_budget\":12000}"
```

5. Append repeated tool events until threshold is crossed.

6. Open session timeline in dashboard.

7. Commit:

```bash
git add .
git commit -m "Phase 6 session management and tool compaction"
```

## Prompt for AI Development
```text
Implement Phase 6 of PromptCompiler: Session Management and Tool Output Compaction.

Context:
Analyze, lossless compile, telemetry, and dashboard traces exist. Add session tracking and safe compaction for long conversations/tool-heavy agents.

Backend requirements:
- Add sessions, session_events, session_summaries models/migrations.
- Add create session, append turn, get session endpoints.
- Use Redis lock for append/compact operations.
- Track token count with existing tokenizer router.
- Trigger compaction when session tokens exceed 70% of target budget.
- Compact repeated JSON tool outputs and old verbose logs.
- Use extractive summaries only; preserve IDs, dates, statuses, error codes, file paths, function names.
- Persist compaction events and summary segments.

Frontend requirements:
- Sessions list and session detail timeline.
- Token growth visualization.
- Compaction markers and before/after stats.
- Preserved entity display.

Constraints:
- Do not use LLM summarization yet.
- Do not add embeddings or RAG pruning.
- Do not break compile/analyze APIs.
- Ensure concurrent appends are safe.
```

## Expected Deliverables
- Session APIs.
- Session tables.
- Redis lock behavior.
- 70% threshold compaction.
- Tool-output compaction.
- Session timeline UI.
- Tests for sessions.

## Manual Testing Checklist
- Functional tests:
  - Create session.
  - Append user/assistant/tool turns.
  - Token count updates.
  - Compaction triggers after 70%.
- Edge cases:
  - Session with all pinned content does not compact pinned text.
  - Invalid session ID returns `404`.
  - Concurrent append does not corrupt turn order.
  - Huge tool JSON is handled.
- UI tests:
  - Timeline renders long sessions.
  - Compaction markers are visible.
  - Mobile timeline is usable.
- API tests:
  - Append requires auth.
  - Cross-org session access denied.
- Database verification:
  - Session events stored in order.
  - Summary segment created after compaction.
- Performance sanity:
  - Append remains fast for moderate session length.
- Failure handling:
  - Redis unavailable returns controlled warning or disables compaction safely.
- Security sanity:
  - Raw sensitive content not logged.

## Exit Criteria
- Long-running sessions can be tracked.
- Tool-heavy sessions can compact safely.
- Session compaction is explainable.
- Redis locking prevents race conditions.

## Common Failure Points
- FIFO deletion of important context.
- Losing tool IDs or error codes.
- Race conditions during concurrent appends.
- Compaction repeatedly compacting the same summary.

# Phase 7 — Query-Aware RAG Optimization

## Goal
Add RAG-specific optimization. Accept structured RAG chunks, split them safely, score query relevance and chunk redundancy, remove lower-value overlapping chunks, and preserve citations/source IDs.

## Features Included
- Structured `rag_chunks` input support in analyze/compile.
- spaCy sentence segmentation.
- 256-token chunk window with 32-token overlap.
- Embedding model setup.
- Query relevance scoring.
- Inter-chunk similarity scoring.
- Query-aware pruning.
- Source/citation preservation.
- RAG analysis UI.

## Features NOT Included Yet
- Vector database.
- Cross-request semantic cache.
- Fine-tuned reranker.
- LLM summarization of RAG chunks.
- Guaranteed nDCG benchmark automation.

## Backend Tasks
1. Install spaCy and sentence-transformers.
2. Add semantic chunker.
3. Add embedding service module.
4. Add relevance scorer:
   - query embedding vs chunk embedding
5. Add redundancy scorer:
   - chunk-to-chunk cosine similarity
6. Add pruning policy:
   - remove only if similar and lower query relevance
   - preserve pinned chunks
   - preserve unique entities/source IDs
7. Return retained/removed chunk IDs.
8. Add metrics:
   - relevance score
   - redundancy score
   - retained/removed flag
9. Add tests with overlapping chunks.

## Frontend Tasks
1. Add RAG Chunk Analysis view.
2. Show retained vs removed chunks.
3. Show relevance/redundancy scores.
4. Show source/citation metadata.
5. Add warning when embeddings are unavailable.

## Database Tasks
Add optional `rag_chunk_metrics`:

- `id`
- `trace_id`
- `source_id`
- `chunk_index`
- `token_count`
- `query_relevance_score`
- `redundancy_score`
- `was_retained`
- `was_removed`
- `reason`

Indexes:

- `rag_chunk_metrics.trace_id`
- `rag_chunk_metrics.source_id`

## Infrastructure / DevOps Tasks
- Add model cache directory.
- Add env:

```env
EMBEDDING_MODEL=sentence-transformers/all-MiniLM-L6-v2
EMBEDDING_DEVICE=cpu
```

- Document first-run model download.
- Add fallback if model is unavailable.

## AI/ML Tasks (if applicable)
- Set up `sentence-transformers/all-MiniLM-L6-v2`.
- Add optional BGE fallback later, not now.
- Normalize embeddings.
- Add deterministic test fixtures where possible.

## Manual Development Steps
1. Create branch:

```bash
git checkout -b codex/phase-7-rag-optimization
```

2. Install packages:

```bash
cd apps/api
pip install spacy sentence-transformers numpy scikit-learn
python -m spacy download en_core_web_sm
pip freeze > requirements.txt
```

3. Add migration:

```bash
alembic revision --autogenerate -m "add rag chunk metrics"
alembic upgrade head
```

4. Add fixture:

```text
apps/api/tests/fixtures/rag_overlapping_chunks.json
```

5. Run test:

```bash
pytest tests/test_rag_optimization.py
```

6. Test via API:

```bash
curl -X POST http://127.0.0.1:8000/v1/compile ^
  -H "Authorization: Bearer pc_dev_xxx" ^
  -H "Content-Type: application/json" ^
  -d @apps/api/tests/fixtures/rag_overlapping_chunks.json
```

7. Commit:

```bash
git add .
git commit -m "Phase 7 query-aware RAG optimization"
```

## Prompt for AI Development
```text
Implement Phase 7 of PromptCompiler: Query-Aware RAG Optimization.

Context:
The app supports analysis, lossless compile, telemetry, dashboard, and sessions. Add RAG chunk optimization using embeddings and query-aware redundancy checks.

Backend requirements:
- Accept rag_chunks with source_id, text, metadata, optional pinned flag.
- Implement semantic chunker using 256-token window and 32-token overlap, aligned to sentence boundaries with spaCy.
- Implement embedding service with all-MiniLM-L6-v2.
- Score query relevance and inter-chunk similarity.
- Prune a chunk only when it is similar to a retained chunk, lower in query relevance, not pinned, and does not contain unique required entities/source evidence.
- Return retained and removed chunk IDs with reasons.
- Persist rag_chunk_metrics.
- Add tests for overlapping chunks, unique citations, pinned chunks, and missing embedding model fallback.

Frontend requirements:
- RAG analysis view showing retained/removed chunks, scores, and reasons.
- Show source/citation metadata.

Constraints:
- Do not add vector DB or semantic cache yet.
- Do not summarize RAG chunks with an LLM.
- Do not remove chunks solely because they are similar.
```

## Expected Deliverables
- RAG chunk optimizer.
- Embedding service.
- Chunk metrics persistence.
- RAG dashboard view.
- Tests for query-aware pruning.

## Manual Testing Checklist
- Functional tests:
  - Similar lower-relevance chunk removed.
  - Similar but higher-relevance chunk retained.
  - Unique citation chunk retained.
  - Pinned RAG chunk retained.
- Edge cases:
  - Empty query disables pruning or returns warning.
  - Embedding model missing falls back to no semantic pruning.
  - Very long chunk is split safely.
- UI tests:
  - Retained/removed labels are clear.
  - Long source IDs do not overflow.
  - Mobile cards remain readable.
- API tests:
  - RAG chunks accepted in analyze and compile.
  - Removed chunk IDs returned.
- Database verification:
  - `rag_chunk_metrics` rows created.
- Performance sanity:
  - Small RAG request finishes under acceptable local latency.
- Failure handling:
  - Embedding exception does not crash compile.
- Security sanity:
  - RAG text not logged.

## Exit Criteria
- RAG optimization works on sample overlapping chunks.
- Source/citation preservation is tested.
- Embedding failure is safe.
- RAG UI explains decisions.

## Common Failure Points
- Removing chunks based only on similarity.
- Not preserving citations.
- Slow CPU embeddings blocking requests.
- Chunking in the middle of important sentence/schema.

# Phase 8 — Semantic Cache and Entity Safety Guards

## Goal
Reduce repeated optimization work while preventing unsafe cache hits. Add entity fingerprinting, cache policy versioning, and Redis-backed cache for safe reuse of transformation plans or optimized payloads.

## Features Included
- Entity extraction/fingerprinting.
- Cache key by org/project/provider/model/mode/policy version.
- Redis cache read/write.
- Safe cache hit checks.
- Similarity threshold placeholder if vector search is not yet available.
- Exact entity match for dates, IDs, proper nouns, amounts, versions, file paths.
- Cache metrics.
- Cache dashboard page.

## Features NOT Included Yet
- Full vector DB semantic search.
- Cross-organization cache.
- Raw/optimized payload caching under zero-retention.
- Learned cache policy.
- Cache-based provider response reuse.

## Backend Tasks
1. Implement entity extractor:
   - regex for dates, IDs, UUIDs, emails, URLs, amounts, percentages, file paths, error codes, versions
   - spaCy NER for names/proper nouns if available
2. Create entity fingerprint hash.
3. Add cache service interface.
4. Add Redis cache backend.
5. Cache transformation plans or optimized payloads only if policy allows.
6. Include:
   - provider
   - model
   - mode
   - policy version
   - pinned fingerprint
   - entity fingerprint
7. Add cache status to compile response.
8. Add metrics for hit/miss/risky miss.
9. Add tests for "Do X" vs "Do not X" style near-hit safety.

## Frontend Tasks
1. Add Cache Metrics page.
2. Show hit/miss rate.
3. Show cache disabled reason.
4. Show risky near-hit count.
5. Show per-project cache settings.

## Database Tasks
Add optional cache metadata table:

- `cache_events`
- `trace_id`
- `cache_status`
- `reason`
- `provider`
- `model`
- `mode`
- `created_at`

Redis keys:

```text
pc:cache:{organization_id}:{project_id}:{provider}:{model}:{mode}:{hash}
```

## Infrastructure / DevOps Tasks
- Add Redis memory policy documentation.
- Add env:

```env
SEMANTIC_CACHE_ENABLED=true
SEMANTIC_CACHE_TTL_SECONDS=86400
SEMANTIC_CACHE_STORE_PAYLOADS=true
```

- Add warning: payload storage must be disabled under zero-retention.

## AI/ML Tasks (if applicable)
- Entity extraction.
- Optional embedding similarity only if already available from Phase 7.
- Do not add vector DB yet.

## Manual Development Steps
1. Create branch:

```bash
git checkout -b codex/phase-8-semantic-cache
```

2. Ensure Redis is running:

```bash
cd infra
docker compose up -d redis
```

3. Add migration:

```bash
cd apps/api
alembic revision --autogenerate -m "add cache events"
alembic upgrade head
```

4. Add tests:

```text
tests/test_entity_fingerprint.py
tests/test_cache_safety.py
```

5. Test Redis manually:

```bash
docker exec -it promptcompiler-redis redis-cli keys "pc:cache:*"
```

6. Commit:

```bash
git add .
git commit -m "Phase 8 semantic cache and entity safety"
```

## Prompt for AI Development
```text
Implement Phase 8 of PromptCompiler: Semantic Cache and Entity Safety Guards.

Context:
Analyze, compile, dashboard, sessions, and RAG optimization exist. Add a conservative Redis-backed cache for optimization results/plans with strict correctness checks.

Backend requirements:
- Implement entity extraction and fingerprinting for dates, IDs, UUIDs, emails, URLs, currency, percentages, versions, file paths, error codes, and proper nouns where spaCy is available.
- Add Redis cache service with safe keys scoped by org/project/provider/model/mode/policy_version.
- Cache lookup must require matching entity fingerprint and pinned fingerprint.
- If embeddings are available, require high similarity threshold; otherwise use exact normalized payload hash only.
- Return cache status: hit, miss, disabled, risky_miss.
- Never cache raw or optimized payload when zero-retention/policy forbids it.
- Add cache metrics and tests for unsafe near-hit cases.

Frontend requirements:
- Cache metrics/settings page.
- Show hit/miss/disabled/risky_miss counts.

Constraints:
- Do not add vector DB.
- Do not cache provider responses.
- Do not weaken safety to improve hit rate.
```

## Expected Deliverables
- Entity fingerprinting.
- Redis cache service.
- Cache events/metrics.
- Safe cache policy.
- Cache dashboard.
- Tests for cache safety.

## Manual Testing Checklist
- Functional tests:
  - Repeated identical compile gets cache hit.
  - Different date gets cache miss.
  - Different ID gets cache miss.
  - Different pinned content gets cache miss.
- Edge cases:
  - Redis unavailable falls back safely.
  - Cache disabled by settings.
  - Zero-retention disables payload cache.
- UI tests:
  - Cache metrics page loads.
  - Disabled state is understandable.
- API tests:
  - Compile response includes cache status.
  - Cache hit does not bypass auth/org policy.
- Database verification:
  - Cache events recorded.
- Performance sanity:
  - Cache hit faster than full compile.
- Failure handling:
  - Redis timeout does not fail compile.
- Security sanity:
  - No cross-org cache hits.
  - Raw prompts not cached under zero-retention.

## Exit Criteria
- Cache improves repeated compile path safely.
- Entity mismatch prevents unsafe hits.
- Zero-retention cache behavior is respected.
- Dashboard exposes cache behavior.

## Common Failure Points
- Optimizing for hit rate over correctness.
- Ignoring policy version.
- Cross-org cache leakage.
- Caching derived sensitive text under zero-retention.

# Phase 9 — Evaluation Pipeline: Retention and Output Quality

## Goal
Add quality verification. Implement Layer 1 semantic retention scoring and an optional asynchronous Layer 2 LLM-as-judge A/B evaluation pipeline with configurable sampling and privacy controls.

## Features Included
- Layer 1 prompt retention score.
- Evaluation result table.
- Async worker using Redis queue.
- Layer 2 sample rate setting.
- Judge adapter interface.
- G-Eval-style rubric:
  - factual consistency
  - instruction adherence
  - task completion
- Evaluation dashboard.
- Zero-retention conflict checks.

## Features NOT Included Yet
- Automatic rollback.
- Human review workflow.
- Custom customer evaluation datasets.
- Multiple judge providers UI.
- Production-grade judge calibration.

## Backend Tasks
1. Add evaluation service.
2. Compute Layer 1 embedding similarity between original and optimized prompt where raw text is available and policy allows.
3. Add worker framework: Celery/RQ/Dramatiq.
4. Add evaluation job table/status.
5. Add judge adapter interface.
6. Add optional OpenAI/Anthropic judge implementation.
7. Add sample-rate logic:
   - default 5%
   - configurable 1-20%
8. Disable Layer 2 under zero-retention unless explicit override.
9. Add evaluation endpoints:
   - `GET /v1/evaluations`
   - `GET /v1/evaluations/{id}`
10. Add tests for privacy gating.

## Frontend Tasks
1. Add Evaluation Metrics page.
2. Show Layer 1 retention distribution.
3. Show Layer 2 job status.
4. Show composite score.
5. Show privacy-disabled state.
6. Add trace detail evaluation panel.

## Database Tasks
Add `evaluation_results`:

- `id`
- `trace_id`
- `layer`
- `retention_score`
- `factual_consistency_score`
- `instruction_adherence_score`
- `task_completion_score`
- `composite_score`
- `judge_model`
- `status`
- `error`
- `created_at`

Add worker job metadata if needed.

## Infrastructure / DevOps Tasks
- Add worker service to Docker Compose.
- Add env:

```env
EVALUATION_WORKER_ENABLED=true
LAYER2_DEFAULT_SAMPLE_RATE=0.05
JUDGE_PROVIDER=openai
OPENAI_API_KEY=...
```

- Add queue dashboard/logging if simple.

## AI/ML Tasks (if applicable)
- Use embeddings from Phase 7 for Layer 1.
- Build judge prompt/rubric for Layer 2.
- Add deterministic tests with mocked judge responses.

## Manual Development Steps
1. Create branch:

```bash
git checkout -b codex/phase-9-evaluation-pipeline
```

2. Install worker dependencies:

```bash
cd apps/api
pip install celery
pip freeze > requirements.txt
```

3. Add migration:

```bash
alembic revision --autogenerate -m "add evaluation results"
alembic upgrade head
```

4. Add API key:

```env
OPENAI_API_KEY=sk-...
JUDGE_PROVIDER=openai
```

5. Start worker:

```bash
celery -A app.workers.celery_app worker --loglevel=info
```

6. Trigger compile and check evaluation:

```bash
curl -X POST http://127.0.0.1:8000/v1/compile ...
curl -H "Authorization: Bearer pc_dev_xxx" http://127.0.0.1:8000/v1/evaluations
```

7. Commit:

```bash
git add .
git commit -m "Phase 9 evaluation pipeline"
```

## Prompt for AI Development
```text
Implement Phase 9 of PromptCompiler: Evaluation Pipeline.

Context:
PromptCompiler can analyze, compile, track sessions, optimize RAG, and cache safely. Add quality verification without blocking the request path.

Backend requirements:
- Add evaluation_results model/migration.
- Implement Layer 1 retention scoring using embeddings when policy allows.
- Add async worker with Redis broker.
- Add Layer 2 sampled A/B evaluation job with G-Eval-style rubric.
- Add judge adapter interface and mocked tests; real provider optional behind env var.
- Respect org sample rate setting.
- Disable external judge calls under zero-retention unless explicitly allowed.
- Add GET /v1/evaluations and trace evaluation details.

Frontend requirements:
- Evaluation dashboard and trace detail panel.
- Show retention score, Layer 2 status, composite score, disabled/privacy states.

Constraints:
- Do not block compile response on Layer 2.
- Do not leak raw prompts in logs.
- Do not implement automatic rollback yet.
- Keep judge prompt isolated and testable.
```

## Expected Deliverables
- Evaluation result schema.
- Layer 1 retention scoring.
- Async Layer 2 worker.
- Judge adapter.
- Evaluation dashboard.
- Privacy gating tests.

## Manual Testing Checklist
- Functional tests:
  - Compile creates Layer 1 result.
  - Layer 2 job queues when sample selected.
  - Worker processes mock judge job.
  - Dashboard shows evaluation status.
- Edge cases:
  - Zero-retention disables external judge.
  - Missing judge API key marks job skipped/failed gracefully.
  - Judge timeout does not affect compile.
- UI tests:
  - Evaluation empty state.
  - Failed job visible.
  - Mobile evaluation cards fit.
- API tests:
  - Evaluation endpoints org-scoped.
  - Sample rate validation works.
- Database verification:
  - Evaluation rows created and updated.
- Performance sanity:
  - Compile latency not affected by Layer 2.
- Failure handling:
  - Worker down leaves queued status visible.
- Security sanity:
  - Raw prompts not logged in worker.

## Exit Criteria
- Quality verification exists.
- External judge calls are asynchronous and policy-controlled.
- Zero-retention conflict is handled correctly.
- Evaluation data appears in dashboard.

## Common Failure Points
- Blocking compile on judge calls.
- Sending sensitive text under zero-retention.
- Treating LLM judge output as infallible.
- No retry/backoff on worker failures.

# Phase 10 — SDK and HTTP Proxy Integrations

## Goal
Make PromptCompiler easy to adopt. Add a Python SDK wrapper and an HTTP proxy that can route provider-compatible requests through PromptCompiler with minimal application changes.

## Features Included
- Python SDK package skeleton.
- `promptcompiler.wrap(client)` for one provider initially.
- Analyze/compile mode configuration per call.
- Trace ID exposure.
- HTTP proxy endpoint.
- Provider-compatible request/response pass-through.
- Streaming support planned or basic non-streaming support first.
- Integration docs.

## Features NOT Included Yet
- Full Anthropic/Gemini SDK parity.
- LangChain callback.
- LlamaIndex postprocessor.
- Production streaming hardening.
- SDK package publishing.

## Backend Tasks
1. Add provider proxy route:
   - `/proxy/openai/...` or `/v1/proxy/{provider}`
2. Parse provider request.
3. Apply configured compile/analyze policy.
4. Forward optimized request to provider.
5. Return provider-compatible response.
6. Add response headers:
   - `X-PromptCompiler-Trace`
   - `X-PromptCompiler-Original-Tokens`
   - `X-PromptCompiler-Optimized-Tokens`
7. Add provider credential handling.
8. Add tests with mocked provider.

## Frontend Tasks
1. Add Integrations page.
2. Show SDK install instructions.
3. Show proxy base URL instructions.
4. Show sample code.
5. Show API key management link.

## Database Tasks
- Add encrypted provider credential storage only if required.
- Otherwise require provider API key pass-through header for MVP.
- Add integration usage metric fields if needed.

## Infrastructure / DevOps Tasks
- Add SDK package folder.
- Add package metadata.
- Add SDK tests.
- Add mocked provider server for tests.
- Add env:

```env
PROXY_ENABLED=true
PROVIDER_KEY_MODE=pass_through
```

## AI/ML Tasks (if applicable)
- None new.

## Manual Development Steps
1. Create branch:

```bash
git checkout -b codex/phase-10-sdk-proxy
```

2. Create SDK folder:

```bash
mkdir -p packages/sdk-python/promptcompiler
cd packages/sdk-python
python -m venv .venv
.venv\Scripts\activate
pip install build pytest httpx
```

3. Add package files:

```text
pyproject.toml
promptcompiler/__init__.py
promptcompiler/client.py
tests/
```

4. Test SDK locally:

```bash
pip install -e .
pytest
```

5. Test proxy with mocked provider, then real provider only if API key available.

6. Add integration docs:

```text
docs/integrations/python-sdk.md
docs/integrations/http-proxy.md
```

7. Commit:

```bash
git add .
git commit -m "Phase 10 SDK and HTTP proxy integrations"
```

## Prompt for AI Development
```text
Implement Phase 10 of PromptCompiler: Python SDK and HTTP Proxy.

Context:
The core product APIs work. Add adoption paths: Python SDK wrapper and HTTP proxy. Start with OpenAI-compatible request shapes.

Backend requirements:
- Add proxy route that accepts OpenAI-style chat/completions or responses-compatible payloads, applies PromptCompiler compile policy, forwards to provider, and returns provider-compatible response.
- Support pass-through provider API key for MVP.
- Add trace metadata headers.
- Mock provider tests required.
- Handle provider errors without exposing secrets.

SDK requirements:
- Create packages/sdk-python.
- Implement promptcompiler.wrap(client) or a lightweight PromptCompiler client wrapper for OpenAI-compatible clients.
- Allow per-call config: mode, session_id, target_token_budget, dry_run/analyze_only.
- Expose trace ID.
- Add tests and README examples.

Frontend requirements:
- Integrations page with SDK and proxy setup instructions.

Constraints:
- Do not build full Anthropic/Gemini SDK support yet.
- Do not publish package yet.
- Do not store provider keys unless encrypted credential storage is implemented.
- Preserve existing APIs.
```

## Expected Deliverables
- Python SDK prototype.
- HTTP proxy MVP.
- Integrations dashboard page.
- Mock provider tests.
- Integration docs.

## Manual Testing Checklist
- Functional tests:
  - SDK can call analyze/compile.
  - Proxy receives provider-style request.
  - Proxy forwards optimized request.
  - Response shape is preserved.
- Edge cases:
  - Provider API key missing.
  - Provider timeout.
  - PromptCompiler compile fails: proxy fallback behavior is clear.
- UI tests:
  - Integration docs readable.
  - Code snippets copy correctly.
- API tests:
  - Proxy requires proper PromptCompiler auth.
  - Provider errors mapped correctly.
- Auth tests:
  - Provider key not logged.
- Database verification:
  - Trace created for proxy request.
- Performance sanity:
  - Proxy overhead measured.
- Failure handling:
  - Upstream provider down returns controlled error.
- Security sanity:
  - No provider secrets in logs/responses.

## Exit Criteria
- A developer can adopt PromptCompiler without manually calling `/compile`.
- SDK and proxy are documented.
- Provider pass-through works in tests.
- Secrets are not stored or leaked.

## Common Failure Points
- Breaking provider response shape.
- Logging provider keys.
- Proxy silently changing request semantics.
- SDK wrapper too magical and hard to debug.

# Phase 11 — Enterprise Controls, Production Hardening, and Launch Readiness

## Goal
Prepare the product for a real staging/production environment. Add zero-retention enforcement, RBAC/Supabase Auth if chosen, audit logs, rate limits, OpenTelemetry, CI/CD, deployment configuration, security hardening, and production readiness checks.

## Features Included
- Zero-retention hard enforcement.
- Raw text storage policy checks.
- Audit log.
- Rate limiting.
- RBAC roles: admin, developer, viewer.
- Supabase Auth or production auth integration.
- OpenTelemetry traces.
- Error tracking.
- Production Dockerfiles.
- Staging/prod environment separation.
- Final security and performance checklist.

## Features NOT Included Yet
- Full billing.
- Enterprise SSO/SAML.
- On-prem packaging.
- Multi-region active-active.
- Marketplace integrations.

## Backend Tasks
1. Add zero-retention policy middleware/checks.
2. Ensure raw prompt text is never persisted when enabled.
3. Disable unsafe cache/evaluation under zero-retention.
4. Add audit events:
   - API key created/revoked
   - settings changed
   - zero-retention changed
   - sample rate changed
5. Add RBAC enforcement for dashboard/admin endpoints.
6. Add rate limiting using Redis.
7. Add OpenTelemetry spans.
8. Add request ID correlation.
9. Add production error handling.
10. Add security tests.

## Frontend Tasks
1. Add real login flow if Supabase Auth is used.
2. Add user role-based navigation.
3. Add audit log page.
4. Add privacy/zero-retention settings page with warnings.
5. Add production error states.
6. Add final responsive pass across all pages.

## Database Tasks
Add:

- `audit_events`
- `rate_limit_events` optional
- role mappings if not already in `users`

Indexes:

- `audit_events.organization_id, created_at`
- `audit_events.actor_user_id`

Review all tables for raw text columns and retention policy compliance.

## Infrastructure / DevOps Tasks
1. Add Dockerfiles for API/web/worker.
2. Add CI pipeline:
   - backend tests
   - frontend lint/build
   - migrations check
   - security scan if possible
3. Add deployment manifests or platform config.
4. Add staging environment.
5. Add production environment.
6. Add secrets management.
7. Add backups for Postgres and ClickHouse.
8. Add uptime monitor.
9. Add error tracking.

## AI/ML Tasks (if applicable)
- Add final privacy gates around embeddings/evaluation.
- Add model download/cache strategy.
- Add fallback behavior when embedding model unavailable.

## Manual Development Steps
1. Create branch:

```bash
git checkout -b codex/phase-11-production-hardening
```

2. Create production environment files:

```text
.env.staging.example
.env.production.example
```

3. Create Supabase project if using Supabase Auth:
   - Go to Supabase dashboard.
   - Create project.
   - Copy project URL and anon/service keys.
   - Configure allowed redirect URLs.
   - Create admin user.

4. Configure secrets:

```env
DATABASE_URL=...
REDIS_URL=...
CLICKHOUSE_URL=...
SUPABASE_URL=...
SUPABASE_SERVICE_ROLE_KEY=...
PROMPTCOMPILER_ENCRYPTION_KEY=...
OPENAI_API_KEY=...
SENTRY_DSN=...
OTEL_EXPORTER_OTLP_ENDPOINT=...
```

5. Add Docker builds:

```bash
docker build -t promptcompiler-api -f apps/api/Dockerfile .
docker build -t promptcompiler-web -f apps/web/Dockerfile .
```

6. Run production-like compose:

```bash
docker compose -f infra/docker-compose.yml -f infra/docker-compose.prod.yml up -d
```

7. Run security tests:

```bash
pytest tests/security
npm run lint
npm run build
```

8. Deploy staging first.

9. Run smoke tests on staging.

10. Tag release:

```bash
git tag v0.1.0-mvp
git push origin v0.1.0-mvp
```

## Prompt for AI Development
```text
Implement Phase 11 of PromptCompiler: Enterprise Controls and Production Hardening.

Context:
The product has core APIs, dashboard, sessions, RAG optimization, cache, evaluation, SDK/proxy. Now prepare for staging/production.

Backend requirements:
- Enforce zero-retention at service boundaries: no raw prompt text in Postgres, ClickHouse, Redis, logs, or external judge calls.
- Add audit_events table and audit writes for sensitive actions.
- Add RBAC roles: admin, developer, viewer.
- Add Redis rate limiting.
- Add OpenTelemetry spans and request IDs.
- Add production-safe error handling and security tests.

Frontend requirements:
- Add auth/login if Supabase is configured.
- Add role-based nav.
- Add audit log page.
- Add privacy settings page with zero-retention warnings.
- Final responsive and error-state polish.

Infra requirements:
- Add Dockerfiles, CI workflow, staging/prod env examples, deployment docs.

Constraints:
- Do not add billing, SSO/SAML, on-prem, or multi-region.
- Do not weaken retention rules for convenience.
- Do not log secrets or raw prompts.
- Keep all previous features working.
```

## Expected Deliverables
- Zero-retention enforcement.
- Audit log.
- RBAC.
- Rate limiting.
- Production Dockerfiles.
- CI/CD workflow.
- Staging/prod docs.
- Monitoring hooks.
- Security test suite.

## Manual Testing Checklist
- Functional tests:
  - Admin can update settings.
  - Developer can use analyze/compile.
  - Viewer can read metrics but not change settings.
  - Audit events created.
- Edge cases:
  - Zero-retention enabled then compile/evaluate/cache.
  - User role changed mid-session.
  - Rate limit exceeded.
- UI tests:
  - Login/logout.
  - Role-based nav.
  - Audit page.
  - Mobile responsiveness across all pages.
- API tests:
  - RBAC enforced.
  - Rate limiting returns `429`.
  - Zero-retention blocks unsafe eval/cache.
- Auth tests:
  - Expired token rejected.
  - Cross-org access denied.
- Database verification:
  - Audit rows created.
  - No raw prompt text in tables under zero-retention.
- Performance sanity:
  - OpenTelemetry overhead acceptable.
  - Rate limiter does not slow normal requests.
- Failure handling:
  - Telemetry provider down does not break API.
  - Error tracking failure does not break API.
- Security sanity:
  - Secrets not committed.
  - API keys hashed.
  - Provider keys encrypted or pass-through only.
  - CORS configured correctly.

## Exit Criteria
- Staging deployment works.
- Security/privacy tests pass.
- Zero-retention behavior is verified.
- CI passes.
- Product is ready for limited MVP users.

## Common Failure Points
- Retention policy only enforced in UI, not backend.
- Audit log missing sensitive setting changes.
- CORS too permissive.
- Rate limits blocking internal worker calls.
- Production env drift from local env.

# Full Project Timeline

| Phase | Estimated Time | Notes |
|---|---:|---|
| Phase 1 — Foundation | 2-4 days | Faster if repo already exists. |
| Phase 2 — Data/Auth | 4-6 days | Critical for all later API work. |
| Phase 3 — Analysis MVP | 5-8 days | First real product milestone. |
| Phase 4 — Lossless Compile | 6-9 days | First optimization milestone. |
| Phase 5 — Observability | 5-8 days | Turns APIs into a usable product. |
| Phase 6 — Sessions/Tools | 7-10 days | More backend complexity and state handling. |
| Phase 7 — RAG Optimization | 8-12 days | Embeddings and relevance scoring add complexity. |
| Phase 8 — Cache/Safety | 5-8 days | Must be conservative. |
| Phase 9 — Evaluation | 7-10 days | Worker, judge, privacy gates. |
| Phase 10 — SDK/Proxy | 7-10 days | Adoption path and provider compatibility. |
| Phase 11 — Production Hardening | 8-14 days | Depends on deployment target. |

Solo MVP estimate for Phases 1-5: **4-7 weeks**.  
Full platform prototype through Phase 11: **10-16 weeks**.

# Dependency Graph

```text
Phase 1 Foundation
  -> Phase 2 Data/Auth
    -> Phase 3 Analysis MVP
      -> Phase 4 Lossless Compile
        -> Phase 5 Observability
          -> Phase 6 Session Management
          -> Phase 7 RAG Optimization
            -> Phase 8 Semantic Cache
              -> Phase 9 Evaluation
        -> Phase 10 SDK/Proxy
          -> Phase 11 Production Hardening
Phase 11 also depends on Phases 2, 5, 8, and 9 for auth, telemetry, cache, and privacy controls.
```

# Recommended Tech Stack Validation

The TRD stack is strong for this product:

- **FastAPI** is a good backend choice because the product is API-heavy, Python-native, and needs NLP/ML libraries.
- **Next.js** is appropriate for a dashboard, trace viewer, prompt inspector, and documentation-heavy UI.
- **PostgreSQL/Supabase** is correct for organizations, users, settings, API keys, and relational state.
- **Redis** is correct for locks, rate limits, worker broker, and cache.
- **ClickHouse** is appropriate for high-volume telemetry, but it should not be added before the core trace UX is useful.
- **spaCy + sentence-transformers** are practical for MVP NLP/embedding workflows.
- **Celery/RQ/Dramatiq** is appropriate for async evaluation; choose one and keep it simple.

Recommendation: for the first MVP, use **PostgreSQL + Redis only** until Phase 5. Add ClickHouse only once trace volume/metrics justify it.

# Scaling Risks

- CPU embedding computation will become the first bottleneck during RAG optimization.
- ClickHouse writes can become noisy if every component emits too many rows.
- Redis cache memory can grow quickly if optimized payloads are cached.
- Session compaction can become slow for very long sessions.
- Proxy mode doubles operational risk because provider latency and PromptCompiler latency combine.
- Dashboard trace pages can become slow if they load raw or overly detailed component data.

# Security Risks

- Raw prompt leakage through logs, telemetry, cache, worker errors, or dashboard traces.
- API keys stored in plaintext.
- Cross-organization trace access due to missing org filters.
- Provider API keys leaked in proxy logs.
- Overly permissive CORS.
- Zero-retention mode enforced only in frontend.
- LLM judge sending sensitive prompts externally.

# Technical Debt Risks

- Mixing provider-specific payload logic throughout the codebase instead of using canonical adapters.
- Adding summarization before lossless safety is solid.
- Treating embeddings as correctness proof.
- Hardcoding model pricing.
- Building dashboard pages directly against DB shapes instead of API contracts.
- No fixtures for regression tests.
- Skipping policy versioning in cache keys.

# Suggested Development Order

1. Build local foundation.
2. Add tenant/auth/settings.
3. Build analyze endpoint.
4. Build analyze dashboard.
5. Add lossless compile with dry-run.
6. Add diff and transformation plan UI.
7. Add trace observability.
8. Add session/tool compaction.
9. Add RAG optimization.
10. Add cache safety.
11. Add evaluation.
12. Add SDK/proxy.
13. Add enterprise hardening.
14. Deploy staging.
15. Run security/performance pass.
16. Launch limited MVP.

# Solo Developer Advice

- Stop at Phase 5 for the first public demo.
- Do not build balanced/aggressive summarization until lossless compile is trusted.
- Keep one golden fixture set and run it after every phase.
- Use small vertical slices: one endpoint, one UI, one test set.
- Avoid building admin/billing until someone needs it.
- Write "known limitations" clearly in the UI and docs.
- Prefer boring infrastructure over clever architecture.
- Use mocked provider calls until the proxy/SDK phase.

# AI Usage Strategy

Use AI for:

- Boilerplate API routes and tests.
- UI scaffolding.
- Pydantic schemas.
- SQL migration drafts.
- Fixture generation.
- Documentation and README updates.
- Test case expansion.

Do not blindly use AI for:

- Security logic.
- API key hashing.
- Zero-retention enforcement.
- Cache correctness.
- Provider payload reconstruction.
- LLM judge prompts used for quality decisions.
- Database migrations in production.

Human review is mandatory for:

- Auth and RBAC.
- Raw prompt storage paths.
- Cache hit policy.
- Evaluation privacy gates.
- Provider key handling.
- Production deployment configs.

# Git Strategy

Branching:

- Use `main` for stable code.
- Use `develop` if multiple people are working.
- Use phase branches: `codex/phase-3-analysis-mvp`.

Commit strategy:

- Small commits by module:
  - `api: add analyze schema`
  - `db: add prompt components migration`
  - `web: add analyze page`
  - `tests: add tokenizer fixtures`

PR strategy:

- One PR per phase.
- PR must include:
  - implementation summary
  - screenshots for UI phases
  - test results
  - migration notes
  - known limitations

Tagging:

- `v0.1.0-analysis-mvp` after Phase 3.
- `v0.2.0-safe-compile` after Phase 4.
- `v0.3.0-observability-mvp` after Phase 5.

# Deployment Strategy

Dev:

- Local Docker Compose.
- Local `.env`.
- Mock provider calls.

Staging:

- Managed Postgres or Supabase.
- Managed Redis.
- ClickHouse Cloud or self-hosted only after telemetry phase.
- Real auth.
- Limited API keys.
- Error tracking enabled.

Production:

- Separate secrets.
- Backups enabled.
- Rate limits enabled.
- Zero-retention tested.
- Observability enabled.
- Staged rollout to trusted users.

Deployment order:

1. Deploy backend.
2. Run migrations.
3. Deploy worker.
4. Deploy frontend.
5. Run smoke tests.
6. Enable traffic.

# Monitoring Strategy

Logs:

- JSON logs.
- Include request ID, org ID, project ID, trace ID.
- Never include raw prompt text or secrets.

Metrics:

- Request count.
- Error rate.
- Latency p50/p95/p99.
- Analyze/compile volume.
- Original vs optimized tokens.
- Cache hit/miss.
- Evaluation job failures.
- Worker queue depth.

Tracing:

- Add OpenTelemetry spans for auth, parsing, tokenization, scoring, compression, cache, provider forwarding, telemetry.

Alerts:

- API 5xx spike.
- Worker queue stuck.
- Redis unavailable.
- Postgres unavailable.
- ClickHouse telemetry failure.
- Provider error spike.
- Unusual 413 spike.

# Final Production Readiness Checklist

- Backend tests pass.
- Frontend build passes.
- Migrations tested on staging.
- API keys hashed.
- Provider keys not logged.
- Zero-retention verified.
- Cross-org access tests pass.
- Rate limits enabled.
- CORS locked down.
- ClickHouse telemetry does not store raw prompts.
- Redis cache respects privacy policy.
- Evaluation disabled under zero-retention unless explicitly allowed.
- Dashboard has empty/error/loading states.
- Mobile UI checked.
- SDK/proxy docs complete.
- Incident rollback plan exists.
- Backups configured.
- Monitoring and alerts configured.
- Security review completed.
- Benchmark claims labeled as measured or target.
- PRD/TRD/execution plan updated to match implementation.

