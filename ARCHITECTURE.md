# 🏗️ System Architecture

## Overview

This project follows a simple **containerized microservice** architecture with an automated CI/CD pipeline. The architecture is intentionally minimal for clarity and learning purposes.

---

## Architecture Diagram

```
┌─────────────────────────────────────────────────────────────────┐
│                        DEVELOPER MACHINE                        │
│                                                                 │
│   ┌──────────┐    git push    ┌──────────────────────────────┐  │
│   │  VS Code │ ─────────────▶ │         GitHub Repo          │  │
│   │  (code)  │                │   main / develop / feature   │  │
│   └──────────┘                └──────────────┬───────────────┘  │
│                                              │                  │
└──────────────────────────────────────────────│──────────────────┘
                                               │ triggers
                                               ▼
┌─────────────────────────────────────────────────────────────────┐
│                     GITHUB ACTIONS (CI/CD)                      │
│                                                                 │
│  ┌──────────┐   ┌──────────┐   ┌──────────┐   ┌────────────┐   │
│  │  Stage 1 │──▶│  Stage 2 │──▶│  Stage 3 │──▶│  Stage 4   │   │
│  │  Lint    │   │   Test   │   │  Build   │   │   Deploy   │   │
│  │ (flake8) │   │ (pytest) │   │ (Docker) │   │(Compose)   │   │
│  └──────────┘   └──────────┘   └──────────┘   └─────┬──────┘   │
│                                                      │          │
└──────────────────────────────────────────────────────│──────────┘
                                                       │ deploys
                                                       ▼
┌─────────────────────────────────────────────────────────────────┐
│                    DEPLOYMENT ENVIRONMENT                       │
│                                                                 │
│   ┌──────────────────────────────────────────────────────────┐  │
│   │                   Docker Compose                         │  │
│   │                                                          │  │
│   │   ┌──────────────────────────────────────────────────┐   │  │
│   │   │           Docker Container (Flask App)           │   │  │
│   │   │                                                  │   │  │
│   │   │   GET /          → Welcome message               │   │  │
│   │   │   GET /health    → Health status                 │   │  │
│   │   │   GET /info      → App metadata                  │   │  │
│   │   │                                                  │   │  │
│   │   │   Port: 5000                                     │   │  │
│   │   └──────────────────────────────────────────────────┘   │  │
│   └──────────────────────────────────────────────────────────┘  │
│                                                                 │
└─────────────────────────────────────────────────────────────────┘
```

---

## Component Breakdown

### 1. Flask Application (`app/src/app.py`)
- A lightweight Python REST API
- Three endpoints: `/`, `/health`, `/info`
- Runs on port 5000
- Stateless — no database or external dependencies

### 2. Unit Tests (`app/tests/test_app.py`)
- Written with `pytest`
- Tests each endpoint for: status code, JSON format, correct values
- Coverage enforced at ≥80% by the pipeline

### 3. Dockerfile (`app/Dockerfile`)
- Base image: `python:3.11-slim` (minimal footprint)
- Layer-optimized: copies `requirements.txt` before source code
- Exposes port 5000

### 4. Docker Compose (`docker-compose.yml`)
- Defines the `web` service
- Maps host port 5000 → container port 5000
- Includes Docker health check on `/health`

### 5. GitHub Actions Pipeline (`.github/workflows/ci-cd.yml`)
- Triggered on push/PR to `main` or `develop`
- Four sequential stages with `needs:` dependencies
- Deploy only runs on `main` branch

---

## Data Flow

```
HTTP Request
     │
     ▼
Docker Container (port 5000)
     │
     ▼
Flask Router (app.py)
     │
     ├── / ────────────▶ home()   → JSON {"message": ..., "status": ...}
     ├── /health ──────▶ health() → JSON {"status": "healthy", "uptime": ...}
     └── /info ────────▶ info()   → JSON {"app": ..., "version": ..., ...}
```

---

## Key Design Decisions

| Decision | Reasoning |
|---|---|
| Stateless API | Simplifies deployment, no database needed |
| Slim Docker base image | Smaller image = faster builds, less attack surface |
| Sequential pipeline stages | Fail-fast: catch cheap errors before expensive ones |
| Deploy only on main | Prevents accidental deployments from feature branches |
| Health check endpoint | Allows Docker and monitoring to verify app liveness |
