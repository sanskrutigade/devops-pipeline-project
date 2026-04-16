# 🛠️ Pipeline Skills

This document defines the reusable skills and competencies employed throughout this DevOps pipeline project. Each skill maps to a tool, technique, or process used in the pipeline.

---

## Skill 1: Python Application Development

**Description:** Build lightweight REST APIs using Python and Flask.

**Applied in:** `app/src/app.py`

**Key techniques:**
- Define routes with `@app.route()` decorator
- Return structured JSON responses using `jsonify()`
- Use application factory pattern for testability
- Keep business logic separated from route handlers

**Example:**
```python
@app.route("/health")
def health():
    return jsonify({"status": "healthy", "uptime": "OK"})
```

---

## Skill 2: Unit Testing with pytest

**Description:** Write and execute automated tests to verify application behavior.

**Applied in:** `app/tests/test_app.py`

**Key techniques:**
- Use `@pytest.fixture` to create a reusable test client
- Test HTTP status codes, response types, and body content
- Use `--cov` flag for coverage measurement
- Enforce minimum coverage with `--cov-fail-under`

**Example:**
```python
def test_health_returns_healthy(client):
    response = client.get("/health")
    data = response.get_json()
    assert data["status"] == "healthy"
```

---

## Skill 3: Code Linting with flake8

**Description:** Enforce consistent Python code style automatically.

**Applied in:** GitHub Actions Stage 1

**Key techniques:**
- Run flake8 on all source and test directories
- Configure max line length for readability
- Use `--statistics` flag to summarize violations
- Treat lint failures as pipeline blockers

**Command:**
```bash
flake8 src/ tests/ --max-line-length=100 --statistics
```

---

## Skill 4: Docker Containerization

**Description:** Package applications into portable, reproducible containers.

**Applied in:** `app/Dockerfile`

**Key techniques:**
- Use slim base images to minimize size
- Layer optimization: copy `requirements.txt` before source code
- Set environment variables for production mode
- Expose correct ports

**Dockerfile pattern:**
```dockerfile
FROM python:3.11-slim
WORKDIR /app
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt
COPY src/ ./src/
EXPOSE 5000
CMD ["python", "src/app.py"]
```

---

## Skill 5: Docker Compose Orchestration

**Description:** Define and manage multi-container environments using a single YAML file.

**Applied in:** `docker-compose.yml`

**Key techniques:**
- Define services, port mappings, and environment variables
- Add health checks for automatic container monitoring
- Use `restart: unless-stopped` for resilience
- Use `--build` flag to always use the latest image

---

## Skill 6: GitHub Actions CI/CD

**Description:** Automate build, test, and deployment workflows using GitHub's built-in CI/CD.

**Applied in:** `.github/workflows/ci-cd.yml`

**Key techniques:**
- Use `on: push/pull_request` triggers
- Chain jobs with `needs:` for sequential execution
- Use `if:` conditions to restrict deploy to `main` only
- Use `actions/checkout@v4` and `actions/setup-python@v5`
- Tag Docker images with `${{ github.sha }}`

---

## Skill 7: Health Check Design

**Description:** Expose a `/health` endpoint so infrastructure can verify app liveness.

**Applied in:** `app/src/app.py`, `docker-compose.yml`, `ci-cd.yml`

**Key techniques:**
- Return `200 OK` with `{"status": "healthy"}` when app is running
- Reference `/health` in Docker Compose healthcheck config
- Use `curl -f` in pipeline smoke tests to fail on non-200 responses

---

## Skill 8: Branching Strategy

**Description:** Use Git branches to control which code gets deployed and when.

**Applied in:** `.github/workflows/ci-cd.yml`

**Strategy:**
```
main     → Full pipeline + Deploy
develop  → Lint + Test + Build (no deploy)
feature  → Lint + Test on PR only
```

**Key rule:** Only verified, reviewed code on `main` triggers deployments.

---

## Skills Summary Matrix

| Skill                        | Stage Used        | Tool            |
|------------------------------|-------------------|-----------------|
| Python App Development       | All               | Flask           |
| Unit Testing                 | Stage 2: Test     | pytest          |
| Code Linting                 | Stage 1: Lint     | flake8          |
| Docker Containerization      | Stage 3: Build    | Docker          |
| Docker Compose Orchestration | Stage 4: Deploy   | Docker Compose  |
| GitHub Actions CI/CD         | All stages        | GitHub Actions  |
| Health Check Design          | Stage 3 + 4       | curl, Flask     |
| Branching Strategy           | Stage 4: Deploy   | Git             |
