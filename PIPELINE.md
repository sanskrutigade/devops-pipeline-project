# 🔄 CI/CD Pipeline Explanation

## What is a CI/CD Pipeline?

**CI (Continuous Integration)** — Automatically build and test code every time a developer pushes changes. Catch bugs early, before they reach production.

**CD (Continuous Deployment)** — Automatically deploy the tested, verified code to the target environment.

Together, they form a pipeline that takes code from a developer's commit all the way to a running application — automatically and reliably.

---

## Our Pipeline at a Glance

```
Developer pushes code to GitHub
             │
             ▼
  ┌──────────────────────┐
  │   STAGE 1: LINT      │  ← flake8 checks code style (PEP 8)
  │   Tool: flake8       │
  └──────────┬───────────┘
             │ passes
             ▼
  ┌──────────────────────┐
  │   STAGE 2: TEST      │  ← pytest runs all unit tests
  │   Tool: pytest       │     Coverage must be ≥ 80%
  └──────────┬───────────┘
             │ passes
             ▼
  ┌──────────────────────┐
  │   STAGE 3: BUILD     │  ← Docker image is built and smoke-tested
  │   Tool: Docker       │
  └──────────┬───────────┘
             │ passes
             ▼
  ┌──────────────────────┐
  │  STAGE 4: PUBLISH    │  ← Docker image is pushed to GHCR
  │   Tool: Docker       │
  └──────────┬───────────┘
             │ passes
             ▼
  ┌──────────────────────┐
  │   STAGE 5: DEPLOY    │  ← App is deployed via Docker Compose
  │   Tool: Docker       │     (only on main branch)
  │         Compose      │
  └──────────────────────┘
```

---

## Stage Details

### 🔍 Stage 1: Lint

**Purpose:** Enforce code style and catch obvious errors before testing.

**Tool:** `flake8` — a Python linting tool that checks:
- PEP 8 compliance (Python style guide)
- Unused imports
- Undefined variable names
- Line length violations

**Command used:**
```bash
flake8 app.py test_app.py --max-line-length=100 --statistics
```

**Outcome:** If any file has style violations, the pipeline stops here. No tests run.

---

### 🧪 Stage 2: Test

**Purpose:** Verify the application behaves correctly through automated tests.

**Tool:** `pytest` + `pytest-cov`

**What's tested:**
- Each API endpoint returns the correct HTTP status code
- Responses are valid JSON
- Response bodies contain expected data
- Unknown routes return 404

**Coverage gate:** The pipeline fails if code coverage drops below **80%**.

**Command used:**
```bash
pytest test_app.py -v --cov=app --cov-report=term-missing --cov-fail-under=80
```

---

### 🐳 Stage 3: Build

**Purpose:** Package the application into a Docker image.

**Steps:**
1. Build the Docker image using the `Dockerfile`
2. Tag the image with the **Git commit SHA** (e.g., `devops-flask-app:a3f1c2d`)
3. Run a **smoke test**: start the container, hit `/health`, confirm it responds
4. Stop the test container

**Why tag with commit SHA?**
Every build is uniquely traceable back to the exact commit that produced it. This is critical for debugging and rollbacks.

---

### 📦 Stage 4: Publish

**Purpose:** Push the verified Docker image to a container registry so it can be deployed and shared.

**Tool:** `docker/login-action` + `docker push`

**What happens:**
- Log in to GitHub Container Registry (`ghcr.io`)
- Tag the locally built image for GHCR
- Push both `latest` and SHA-tagged images

**Why publish?**
Publishing the image captures the build artifact in a registry, enabling traceable releases and easier deployment.

---

### 🚀 Stage 5: Deploy

**Purpose:** Start the application in the target environment.

**Condition:** Only runs when code is pushed to `main` — not on feature branches or develop.

**Steps:**
1. `docker-compose up -d --build` — start container in background, rebuild image
2. Wait 10 seconds for startup
3. Hit `/health` endpoint to confirm deployment succeeded
4. Print running container list with `docker ps`

---

## How Stages Connect (Dependency Chain)

```yaml
lint           # runs first, no dependencies
test:
  needs: lint  # only runs if lint passes

build:
  needs: test  # only runs if tests pass

publish:
  needs: build # only runs if build passes
  if: github.ref == 'refs/heads/main'  # only on main branch

deploy:
  needs: publish # only runs if publish passes
  if: github.ref == 'refs/heads/main'  # only on main branch
```

This is the **fail-fast** principle: problems are caught at the earliest and cheapest stage.

---

## Trigger Conditions

| Event                  | Stages That Run          |
|------------------------|--------------------------|
| Push to `main`         | Lint → Test → Build → Publish → Deploy |
| Push to `develop`      | Lint → Test → Build (no deploy) |
| PR to `main`           | Lint → Test → Build (no deploy) |
| Push to feature branch | No pipeline runs         |

---

## Reading the GitHub Actions Dashboard

1. Go to your repository on GitHub
2. Click the **Actions** tab
3. Click on any workflow run to see details
4. Each job (stage) shows ✅ pass, ❌ fail, or ⏭️ skipped
5. Click into any stage to see the full terminal output

---

## What Happens When Something Fails?

| Failure Point | Impact                                         |
|---------------|------------------------------------------------|
| Lint fails    | Test, Build, Deploy all skipped               |
| Test fails    | Build, Deploy all skipped                     |
| Build fails   | Deploy skipped                                |
| Deploy fails  | Pipeline ends with error, previous deploy unchanged |

The developer receives an email notification from GitHub and must fix the issue before the code can be deployed.
