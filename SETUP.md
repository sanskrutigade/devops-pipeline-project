# ⚙️ Setup Guide

## Prerequisites

Ensure the following tools are installed on your machine:

| Tool          | Version  | Check Command         |
|---------------|----------|-----------------------|
| Python        | 3.11+    | `python --version`    |
| pip           | latest   | `pip --version`       |
| Docker        | 20.0+    | `docker --version`    |
| Docker Compose| 2.0+     | `docker compose version` |
| Git           | 2.0+     | `git --version`       |

---

## Option A — Run Locally (Without Docker)

### Step 1: Clone the Repository
```bash
git clone https://github.com/<your-username>/devops-pipeline-project.git
cd devops-pipeline-project
```

### Step 2: Install Python Dependencies
```bash
cd app
pip install -r requirements.txt
```

### Step 3: Run the Application
```bash
python src/app.py
```

### Step 4: Test the Endpoints
Open your browser or use curl:
```bash
curl http://localhost:5000/
curl http://localhost:5000/health
curl http://localhost:5000/info
```

---

## Option B — Run with Docker

### Step 1: Build the Image
```bash
cd app
docker build -t devops-flask-app .
```

### Step 2: Run the Container
```bash
docker run -p 5000:5000 devops-flask-app
```

### Step 3: Test
```bash
curl http://localhost:5000/health
```

---

## Option C — Run with Docker Compose (Recommended)

### Step 1: From Project Root
```bash
docker-compose up --build
```

### Step 2: Verify It's Running
```bash
docker-compose ps
curl http://localhost:5000/health
```

### Step 3: Stop the Application
```bash
docker-compose down
```

---

## Running Tests

### Run All Tests
```bash
cd app
pytest tests/ -v
```

### Run Tests with Coverage Report
```bash
cd app
pytest tests/ -v --cov=src --cov-report=term-missing
```

Expected output:
```
tests/test_app.py::test_home_status_code PASSED
tests/test_app.py::test_home_returns_json PASSED
tests/test_app.py::test_home_message PASSED
tests/test_app.py::test_health_status_code PASSED
...
---------- coverage: 95% ----------
```

---

## Running the Linter

```bash
cd app
flake8 src/ tests/ --max-line-length=100 --statistics
```

If there are no output lines, the code passes all lint checks.

---

## Setting Up GitHub Actions

1. Push this project to a GitHub repository.
2. The workflow file at `.github/workflows/ci-cd.yml` will be automatically detected.
3. Navigate to the **Actions** tab in your GitHub repository to see the pipeline run.
4. Every push to `main` or `develop` will trigger the full pipeline.

---

## Troubleshooting

| Problem | Solution |
|---|---|
| `ModuleNotFoundError: flask` | Run `pip install -r requirements.txt` inside `app/` |
| Port 5000 already in use | Run `lsof -i :5000` and kill the process, or change port |
| Docker build fails | Ensure Docker daemon is running: `docker info` |
| Tests fail with import error | Ensure you're running `pytest` from inside the `app/` directory |
