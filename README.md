# PCI DSS Configuration Assessment Platform

Enterprise configuration review management platform for PCI DSS firewall and network device assessments.

## Phase 1 Scope

This repository currently implements the Phase 1 foundation:

- FastAPI backend with clean architecture boundaries
- PostgreSQL data model with Alembic migrations
- JWT access tokens and refresh tokens
- Role-based access control for Admin, Consultant, and Client users
- Organization, client, project, and dashboard APIs
- Next.js frontend dashboard and project management screens
- Docker Compose development stack
- Seed data for local evaluation

Later phases will add the parser engine, rule engine, findings, evidence, reports, notifications, and audit-log depth.

## Quick Start

### Prerequisites

- Docker and Docker Compose
- Node.js 20+ for local frontend development
- Python 3.12+ for local backend development

### Run with Docker Compose

```bash
cp backend/.env.example backend/.env
docker compose up --build
```

Services:

- Frontend: http://localhost:3000
- API: http://localhost:8000
- API docs: http://localhost:8000/docs
- PostgreSQL: localhost:5432

### Seeded Users

| Role | Email | Password |
| --- | --- | --- |
| Admin | admin@example.com | ChangeMe123! |
| Consultant | consultant@example.com | ChangeMe123! |
| Client | client@example.com | ChangeMe123! |

## Local Backend

```bash
cd backend
python -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
alembic upgrade head
uvicorn app.main:app --reload
```

## Local Frontend

```bash
cd frontend
npm install
npm run dev
```

## Architecture

The backend follows clean architecture principles:

- `app/api`: REST controllers and dependency wiring
- `app/core`: settings, security, logging
- `app/domain`: enums and domain-facing schemas
- `app/models`: SQLAlchemy persistence models
- `app/repositories`: database access
- `app/services`: business orchestration

The frontend keeps API access in `src/lib` and UI composition in `src/app` and `src/components`.

## Testing

```bash
cd backend && pytest
cd frontend && npm run lint
```
