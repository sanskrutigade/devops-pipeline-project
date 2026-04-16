# 📋 Project Requirements

## Functional Requirements

### Application
- FR-01: The application must expose a REST API using Python and Flask.
- FR-02: The API must implement at least three endpoints: `/`, `/health`, and `/info`.
- FR-03: The `/health` endpoint must return a JSON response with a `status` field indicating application health.
- FR-04: The `/info` endpoint must return application metadata including name and version.

### Testing
- FR-05: Unit tests must be written using `pytest` covering all three endpoints.
- FR-06: Test coverage must be at least **80%** across the source code.
- FR-07: Tests must include positive cases, JSON content-type checks, and a 404 case.

### Containerization
- FR-08: The application must be containerized using a `Dockerfile` based on `python:3.11-slim`.
- FR-09: The container must expose port 5000 and run the Flask app on startup.
- FR-10: A `docker-compose.yml` must define the service, port mapping, and health check.

### CI/CD Pipeline
- FR-11: The pipeline must be implemented using GitHub Actions.
- FR-12: The pipeline must run automatically on push or pull request to `main` or `develop`.
- FR-13: The pipeline must consist of four sequential stages: Lint → Test → Build → Deploy.
- FR-14: Each stage must only run if the previous stage passes (fail-fast strategy).
- FR-15: The Deploy stage must only trigger on pushes to the `main` branch.

---

## Non-Functional Requirements

### Performance
- NFR-01: The entire pipeline must complete in under **3 minutes** on GitHub Actions.
- NFR-02: The Flask application must respond to requests within **200ms** under normal load.

### Reliability
- NFR-03: The Docker container must include a health check with retry logic.
- NFR-04: The CI/CD pipeline must fail fast — if lint fails, test/build/deploy do not run.

### Portability
- NFR-05: The project must run on any machine with Docker and Docker Compose installed.
- NFR-06: All dependencies must be pinned to specific versions in `requirements.txt`.

### Maintainability
- NFR-07: Code must follow PEP 8 standards enforced by flake8 with max line length of 100.
- NFR-08: All pipeline stages must be clearly named and commented in the workflow YAML.
- NFR-09: Documentation must cover setup, architecture, and pipeline explanation.

### Security
- NFR-10: The Docker image must use a slim base image to minimize attack surface.
- NFR-11: The Flask app must run in production mode (not debug) inside the container.

---

## Constraints

- The project is scoped as a **college mini project** — simplicity and clarity are prioritized.
- No cloud provider (AWS/GCP/Azure) deployment is required; local Docker Compose is sufficient.
- No database integration is required for this version.
- GitHub must be used as the remote repository for CI/CD integration.

---

## Deliverables

| Deliverable            | Description                                      |
|------------------------|--------------------------------------------------|
| `app/src/app.py`       | Flask REST API source code                       |
| `app/tests/`           | Unit test suite                                  |
| `app/Dockerfile`       | Container image definition                       |
| `docker-compose.yml`   | Local deployment configuration                   |
| `.github/workflows/`   | GitHub Actions CI/CD pipeline                    |
| `docs/`                | Architecture, setup, and pipeline documentation  |
| `requirements.md`      | This document                                    |
| `strategy.md`          | Pipeline strategy and design decisions           |
