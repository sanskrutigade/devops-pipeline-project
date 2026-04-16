# 🗺️ Pipeline Strategy

## Overview

This document outlines the strategic decisions behind the DevOps pipeline design, including the tools chosen, stage ordering rationale, branching strategy, and deployment approach.

---

## Pipeline Philosophy

The pipeline follows two core DevOps principles:

1. **Fail Fast** — Problems are caught as early as possible. Lint errors stop the pipeline before tests even run, saving compute time and giving developers immediate feedback.
2. **Incremental Confidence** — Each stage increases confidence in the code. You only build a Docker image after tests pass; you only deploy after the image is verified.

---

## Stage-by-Stage Strategy

### Stage 1 — Lint (flake8)
**Why first?** Linting is the cheapest and fastest check. It catches syntax issues, unused imports, and style violations before we waste time running tests on broken code.

**Tool: flake8**
- Enforces PEP 8 Python style guide
- Max line length set to 100 (relaxed from 79 for readability)
- Runs on both `src/` and `tests/` directories

---

### Stage 2 — Test (pytest)
**Why after lint?** Tests are more expensive (they spin up the Flask app). Running them only after lint passes avoids wasted effort.

**Tool: pytest + pytest-cov**
- Coverage threshold set at 80% — fails the build if coverage drops
- Verbose output (`-v`) for clear test names in CI logs
- Tests cover: status codes, JSON responses, content types, and 404 behavior

---

### Stage 3 — Build (Docker)
**Why after test?** We only invest time building a Docker image if the code is clean and tested.

**Strategy:**
- Image is tagged with the **commit SHA** (`github.sha`) for full traceability
- Also tagged as `latest` for convenience
- A **smoke test** runs the container and hits `/health` to verify it starts correctly
- Uses Docker Buildx for efficient layer caching

---

### Stage 4 — Deploy (Docker Compose)
**Why only on `main`?** We don't want every feature branch push to trigger a deployment. Only production-ready code merged to `main` gets deployed.

**Strategy:**
- `docker-compose up -d --build` — detached mode, rebuilds image
- A post-deploy health check confirms the app is responding
- `docker ps` outputs running containers for audit visibility

---

## Branching Strategy

```
main ────────────────────────────── Production deployments
  │
  └── develop ──────────────────── Integration branch
        │
        └── feature/xxx ─────────── Developer feature branches
```

| Branch    | Triggers                     | Deploys? |
|-----------|------------------------------|----------|
| `main`    | Full pipeline (all 4 stages) | ✅ Yes   |
| `develop` | Lint + Test + Build only     | ❌ No    |
| `feature` | Lint + Test (on PR to main)  | ❌ No    |

---

## Tool Selection Rationale

| Tool           | Alternative Considered | Why Chosen                                      |
|----------------|------------------------|-------------------------------------------------|
| Flask          | Django, FastAPI        | Minimal, easy to understand for beginners        |
| pytest         | unittest               | Simpler syntax, better output, fixture support  |
| flake8         | pylint, black          | Lightweight, fast, PEP 8 focused                |
| Docker         | Virtualenv only        | Reproducible environment, industry standard     |
| GitHub Actions | Jenkins, CircleCI      | Free, integrated with GitHub, no setup needed   |
| Docker Compose | Kubernetes             | Simpler for local/college-level deployment      |

---

## Risk Mitigation

| Risk                              | Mitigation Strategy                              |
|-----------------------------------|--------------------------------------------------|
| Pipeline takes too long           | Fail-fast ordering; lint runs before tests       |
| Docker image doesn't start        | Smoke test in Build stage hits `/health`         |
| Coverage drops silently           | `--cov-fail-under=80` enforced in pipeline       |
| Deployment breaks production      | Deploy only runs on `main` after all stages pass |
| Dependency version conflicts      | All versions pinned in `requirements.txt`        |

---

## Future Improvements (Beyond Scope)

- Add a **security scanning** stage (e.g., Bandit for Python, Trivy for Docker)
- Push Docker image to **Docker Hub** or **GitHub Container Registry**
- Add **staging environment** before production deploy
- Integrate **Slack/email notifications** on pipeline failure
