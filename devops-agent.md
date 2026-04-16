# 🤖 DevOps Agent Definitions

This file defines the roles, responsibilities, and decision-making guidelines for agents involved in this DevOps pipeline project.

---

## Agent 1: CI Agent (Continuous Integration)

**Role:** Automated quality gate guardian

**Responsibilities:**
- Trigger on every code push or pull request
- Execute lint checks using flake8
- Run the full unit test suite with pytest
- Report pass/fail status back to the developer
- Block merges if any check fails

**Decision Rules:**
- If lint fails → block all downstream stages, notify developer
- If tests fail → block build and deploy stages
- If coverage < 80% → treat as test failure
- If all pass → hand off to Build Agent

**Tooling:**
- Runtime: GitHub Actions `ubuntu-latest`
- Linter: `flake8 7.1.0`
- Test runner: `pytest 8.2.2` with `pytest-cov 5.0.0`

---

## Agent 2: Build Agent (Docker Image Builder)

**Role:** Packaging and verification specialist

**Responsibilities:**
- Build Docker image from the `Dockerfile`
- Tag image with commit SHA and `latest`
- Run a smoke test to verify container starts correctly
- Confirm `/health` endpoint is reachable before passing

**Decision Rules:**
- If Docker build fails → stop pipeline, report error
- If smoke test fails (container doesn't respond to `/health`) → stop pipeline
- If smoke test passes → hand off to Deploy Agent

**Tooling:**
- Runtime: GitHub Actions `ubuntu-latest`
- Docker Buildx for efficient layer caching
- Smoke test: `curl -f http://localhost:5000/health`

---

## Agent 3: Deploy Agent (Deployment Controller)

**Role:** Production deployment gatekeeper

**Responsibilities:**
- Deploy application only on pushes to `main` branch
- Use Docker Compose to start/restart the service
- Perform a post-deployment health check
- Log running container state after deployment

**Decision Rules:**
- If branch is NOT `main` → skip entirely (no deployment)
- If `docker-compose up` fails → report failure, do not proceed
- If post-deploy health check fails → report failure
- If all steps pass → deployment is complete ✅

**Tooling:**
- Runtime: GitHub Actions `ubuntu-latest`
- Deployment tool: `docker-compose up -d --build`
- Health check: `curl -f http://localhost:5000/health`

---

## Agent Interaction Flow

```
Developer (push)
      │
      ▼
  CI Agent
  ┌─────────┐
  │  Lint   │──── FAIL ──▶ ❌ Notify Developer, Stop
  └────┬────┘
       │ PASS
  ┌────▼────┐
  │  Test   │──── FAIL ──▶ ❌ Notify Developer, Stop
  └────┬────┘
       │ PASS
       ▼
  Build Agent
  ┌─────────┐
  │  Build  │──── FAIL ──▶ ❌ Notify Developer, Stop
  └────┬────┘
       │ PASS
       ▼
  Deploy Agent
  ┌──────────┐
  │  Deploy  │──── Only if branch = main
  └────┬─────┘
       │ PASS
       ▼
  ✅ Application Live
```

---

## Agent Configuration Summary

| Agent        | Trigger               | Condition           | Output             |
|--------------|-----------------------|---------------------|--------------------|
| CI Agent     | Push / PR             | Always              | Lint + Test result |
| Build Agent  | After CI passes       | Always              | Docker image       |
| Deploy Agent | After Build passes    | `main` branch only  | Running container  |
