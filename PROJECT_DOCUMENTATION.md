# 🚀 DevOps Pipeline Project - Complete Documentation

**Version:** 2.0.0  
**Last Updated:** April 17, 2026  
**Project:** To-Do REST API with CI/CD Pipeline

---

## 📋 Table of Contents

1. [Project Overview](#project-overview)
2. [Architecture & Flow](#architecture--flow)
3. [Tech Stack](#tech-stack)
4. [How to Run](#how-to-run)
5. [How to Test](#how-to-test)
6. [API Reference](#api-reference)
7. [API Response Meanings](#api-response-meanings)
8. [Use Cases](#use-cases)
9. [Developer Integration Guide](#developer-integration-guide)
10. [CI/CD Pipeline Explanation](#cicd-pipeline-explanation)
11. [Troubleshooting](#troubleshooting)

---

## Project Overview

### What is this project?

This is a **college-level DevOps CI/CD pipeline demonstration** built around a practical **To-Do REST API**. It showcases:

- A fully functional REST API for managing to-do items
- Automated testing with high code coverage (80%+)
- Code quality enforcement via linting
- Docker containerization
- Multi-stage CI/CD pipeline via GitHub Actions
- Automated deployment

### Why this project?

Most college projects demonstrate either:
- A good app with no DevOps
- A good DevOps setup with a meaningless app

This project combines **both**: a real, usable API protected by enterprise-grade CI/CD practices.

### Project Goals

✅ Teach DevOps fundamentals (CI/CD, Docker, automated testing)  
✅ Demonstrate best practices (fail-fast, artifact versioning, health checks)  
✅ Create a deployable application  
✅ Show real-world workflow patterns  

---

## Architecture & Flow

### System Architecture

```
┌─────────────────────────────────────────────────────────┐
│                   Developer's Machine                    │
│  ┌──────────────┐                                        │
│  │  Edit Code   │                                        │
│  │   & Tests    │                                        │
│  └──────┬───────┘                                        │
│         │                                                │
│         ▼                                                │
│  ┌──────────────┐                                        │
│  │  Git Push    │                                        │
│  │   to main    │                                        │
│  └──────┬───────┘                                        │
└─────────┼───────────────────────────────────────────────┘
          │
          ▼
┌─────────────────────────────────────────────────────────┐
│              GitHub (Repository + Actions)               │
│                                                         │
│  ┌──────────────────────────────────────────────────┐  │
│  │         CI/CD Pipeline Triggers                   │  │
│  │                                                   │  │
│  │  ┌──────────┐   ┌────────┐   ┌───────┐          │  │
│  │  │  LINT    │──▶│  TEST  │──▶│ BUILD │          │  │
│  │  │ flake8   │   │ pytest │   │ Docker│          │  │
│  │  └──────────┘   └────────┘   └───┬───┘          │  │
│  │                                   │               │  │
│  │                    ┌──────────────▼──────────┐   │  │
│  │                    │  PUBLISH (GHCR)         │   │  │
│  │                    │ Push to Registry         │   │  │
│  │                    └──────────────┬───────────┘   │  │
│  │                                   │               │  │
│  │                    ┌──────────────▼──────────┐   │  │
│  │                    │  DEPLOY (Docker Compose)│   │  │
│  │                    │  (only on main branch)  │   │  │
│  │                    └──────────────────────────┘   │  │
│  │                                                   │  │
│  └──────────────────────────────────────────────────┘  │
│                                                         │
│  Artifacts:                                             │
│  - Test Report ✓                                        │
│  - Coverage Report ✓                                    │
│  - Docker Image (ghcr.io/user/devops-flask-app)       │
│                                                         │
└─────────────────────────────────────────────────────────┘
          │
          ▼
┌─────────────────────────────────────────────────────────┐
│           Running Application (Production)               │
│                                                         │
│  ┌──────────────────────────────────────────────────┐  │
│  │  Docker Container                                │  │
│  │  ┌──────────────────────────────────────────┐   │  │
│  │  │  Flask To-Do API                          │   │  │
│  │  │  Listening on port 5000                   │   │  │
│  │  │                                            │   │  │
│  │  │  GET    /todos                             │   │  │
│  │  │  POST   /todos                             │   │  │
│  │  │  PUT    /todos/:id                         │   │  │
│  │  │  DELETE /todos/:id                         │   │  │
│  │  │                                            │   │  │
│  │  │  Health: GET /health ✓                    │   │  │
│  │  └──────────────────────────────────────────┘   │  │
│  │                                                  │  │
│  └──────────────────────────────────────────────────┘  │
│                                                         │
└─────────────────────────────────────────────────────────┘
```

### Data Flow

**Request → Processing → Response**

```
Client Request
      │
      ▼
Flask Route Handler
      │
      ▼
Validation (title required? ID exists?)
      │
      ├─ Valid ──▶ Process (Create/Read/Update/Delete)
      │                │
      │                ▼
      │          Update in-memory storage
      │                │
      │                ▼
      │          Return JSON + Status Code
      │
      └─ Invalid ──▶ Return Error JSON + Status Code
                      (400 Bad Request or 404 Not Found)

      ▼
Client receives JSON response
```

---

## Tech Stack

| Layer            | Technology              | Purpose                     |
|------------------|-------------------------|-----------------------------|
| **Application**  | Python 3.11 + Flask     | REST API server             |
| **Testing**      | pytest + pytest-cov     | Unit tests & coverage       |
| **Code Quality** | flake8                  | Style checking & linting    |
| **Containerization** | Docker              | Application packaging       |
| **Orchestration** | Docker Compose          | Multi-container management  |
| **CI/CD**        | GitHub Actions          | Automated pipeline          |
| **Registry**     | GitHub Container Registry (GHCR) | Docker image storage |
| **VCS**          | Git + GitHub            | Version control             |

---

## How to Run

### Option 1: Run Locally (Python)

**Prerequisites:**
- Python 3.11+
- pip (Python package manager)

**Steps:**

```powershell
# 1. Navigate to project
cd D:\Devops

# 2. Install dependencies
pip install -r requirements.txt

# 3. Start the server
python app.py
```

**Output:**
```
 * Serving Flask app 'app'
 * Debug mode: off
 * Running on all addresses (0.0.0.0)
 * Running on http://127.0.0.1:5000
Press CTRL+C to quit
```

**Access:** Open browser or use curl → `http://localhost:5000`

---

### Option 2: Run with Docker Compose

**Prerequisites:**
- Docker Desktop installed and running
- WSL2 (Windows) or native Docker (Linux/Mac)

**Steps:**

```powershell
# 1. Navigate to project
cd D:\Devops

# 2. Build and start container
docker-compose up --build

# 3. Wait for startup (10-15 seconds)
# 4. Access the app
```

**To stop:**
```powershell
docker-compose down
```

---

### Option 3: Run with Docker CLI

```powershell
# Build image
docker build -t devops-flask-app:latest .

# Run container
docker run -p 5000:5000 devops-flask-app:latest

# Access at http://localhost:5000
```

---

## How to Test

### Unit Tests (Local)

```powershell
# Run all tests with output
pytest test_app.py -v

# Run tests with coverage report
pytest test_app.py -v --cov=app --cov-report=term-missing

# Run specific test
pytest test_app.py::test_create_todo -v
```

**What's tested:**
- ✅ Home endpoint returns 200
- ✅ Health check works
- ✅ Info endpoint contains version
- ✅ Create to-do (valid & invalid)
- ✅ Get all to-dos
- ✅ Get single to-do (exists & 404)
- ✅ Update to-do
- ✅ Delete to-do
- ✅ 404 for unknown routes

**Test count:** 13 tests  
**Coverage requirement:** 80%+ (enforced by CI/CD)

---

### Code Quality Checks

```powershell
# Run linter
flake8 app.py test_app.py --max-line-length=100

# No output = success (zero violations)
```

**What's checked:**
- PEP 8 style compliance
- Unused imports
- Line length (max 100)
- Syntax errors
- Naming conventions

---

### Manual API Testing

```powershell
# Test 1: Create to-do
curl -X POST http://localhost:5000/todos \
  -H "Content-Type: application/json" \
  -d '{"title": "My first task", "description": "Learn DevOps"}'

# Expected: 201 Created + JSON with id, title, description, completed=false

# Test 2: Get all to-dos
curl http://localhost:5000/todos

# Expected: 200 OK + JSON array

# Test 3: Get specific to-do
curl http://localhost:5000/todos/1

# Expected: 200 OK + JSON object

# Test 4: Update to-do
curl -X PUT http://localhost:5000/todos/1 \
  -H "Content-Type: application/json" \
  -d '{"completed": true}'

# Expected: 200 OK + updated JSON

# Test 5: Delete to-do
curl -X DELETE http://localhost:5000/todos/1

# Expected: 200 OK + {"message": "Todo deleted"}

# Test 6: Error handling (404)
curl http://localhost:5000/todos/999

# Expected: 404 Not Found + {"error": "Todo not found"}

# Test 7: Error handling (400)
curl -X POST http://localhost:5000/todos \
  -H "Content-Type: application/json" \
  -d '{"description": "No title"}'

# Expected: 400 Bad Request + {"error": "Title is required"}
```

---

## API Reference

### Base URL
```
http://localhost:5000
```

### Endpoints

#### 1. Home
```
GET /
```
**Response (200):**
```json
{
  "message": "Welcome to the To-Do API!",
  "status": "running",
  "version": "2.0.0"
}
```

---

#### 2. Health Check
```
GET /health
```
**Response (200):**
```json
{
  "status": "healthy",
  "uptime": "OK"
}
```
**Use:** CI/CD pipelines use this to verify the service is alive

---

#### 3. App Info
```
GET /info
```
**Response (200):**
```json
{
  "app": "To-Do API",
  "version": "2.0.0",
  "language": "Python + Flask",
  "pipeline": "GitHub Actions"
}
```

---

#### 4. Get All To-Dos
```
GET /todos
```
**Response (200):**
```json
[
  {
    "id": 1,
    "title": "Build DevOps pipeline",
    "description": "Complete the college project",
    "completed": false
  },
  {
    "id": 2,
    "title": "Write documentation",
    "description": "Create comprehensive docs",
    "completed": true
  }
]
```

---

#### 5. Create To-Do
```
POST /todos
Content-Type: application/json

{
  "title": "Learn Kubernetes",
  "description": "Study K8s fundamentals"
}
```

**Response (201 Created):**
```json
{
  "id": 3,
  "title": "Learn Kubernetes",
  "description": "Study K8s fundamentals",
  "completed": false
}
```

**Error (400 Bad Request) - missing title:**
```json
{
  "error": "Title is required"
}
```

---

#### 6. Get Single To-Do
```
GET /todos/:id
```

**Example:** `GET /todos/1`

**Response (200):**
```json
{
  "id": 1,
  "title": "Build DevOps pipeline",
  "description": "Complete the college project",
  "completed": false
}
```

**Error (404 Not Found):**
```json
{
  "error": "Todo not found"
}
```

---

#### 7. Update To-Do
```
PUT /todos/:id
Content-Type: application/json

{
  "title": "Updated title",
  "description": "Updated description",
  "completed": true
}
```

**Response (200):**
```json
{
  "id": 1,
  "title": "Updated title",
  "description": "Updated description",
  "completed": true
}
```

**Error (404):**
```json
{
  "error": "Todo not found"
}
```

---

#### 8. Delete To-Do
```
DELETE /todos/:id
```

**Example:** `DELETE /todos/1`

**Response (200):**
```json
{
  "message": "Todo deleted"
}
```

**Error (404):**
```json
{
  "error": "Todo not found"
}
```

---

## API Response Meanings

### Status Codes Explained

| Code | Name                | Meaning                                                 | Example Scenario         |
|------|---------------------|---------------------------------------------------------|--------------------------|
| 200  | OK                  | Request succeeded, data returned                        | GET /todos works fine     |
| 201  | Created             | Resource successfully created                           | POST /todos succeeds      |
| 400  | Bad Request         | Invalid input (missing required fields, wrong format)   | Missing title in POST     |
| 404  | Not Found           | Resource doesn't exist                                  | GET /todos/999            |

### JSON Response Fields

**To-Do Object:**
```json
{
  "id": 1,                    // Unique identifier (auto-generated)
  "title": "Task name",       // Required, user-provided
  "description": "Details",   // Optional, user-provided
  "completed": false          // Boolean, tracks completion status
}
```

**Error Object:**
```json
{
  "error": "Error message"    // Describes what went wrong
}
```

**Success Message:**
```json
{
  "message": "Success text"   // Confirmation message
}
```

---

## Use Cases

### 1. Personal Task Manager
- User creates to-dos for daily tasks
- Marks tasks complete as they progress
- Reviews completed items

**API Flow:**
```
POST /todos (create)
  ↓
GET /todos (list)
  ↓
PUT /todos/1 (mark complete)
  ↓
GET /todos (verify)
```

---

### 2. Team Project Tracker
- Team members see shared tasks
- Update task status in real-time
- Delete completed or cancelled tasks

**API Flow:**
```
POST /todos × 10 (create tasks)
  ↓
GET /todos (team views all)
  ↓
PUT /todos/5 (team member claims task)
  ↓
PUT /todos/5 (mark complete)
  ↓
DELETE /todos/5 (remove from list)
```

---

### 3. CI/CD Integration
- Automated deployments track tasks
- Pipeline updates status before/after deployment
- Alerts can query /health endpoint

**API Flow:**
```
GET /health (verify API is live)
  ↓
POST /todos (log deployment start)
  ↓
PUT /todos/N (mark deployment complete)
```

---

### 4. Monitoring & Observability
- Health endpoint polled every 30 seconds
- Alerts fire if /health returns non-200
- Info endpoint shows deployed version

**API Flow:**
```
GET /health (every 30s)
  ↓
GET /info (check deployed version)
```

---

## Developer Integration Guide

### Step 1: Clone the Repository

```bash
git clone https://github.com/sanskrutigade/devops-pipeline-project.git
cd devops-pipeline-project
```

---

### Step 2: Set Up Local Environment

```powershell
# Create virtual environment (optional but recommended)
python -m venv venv
venv\Scripts\activate

# Install dependencies
pip install -r requirements.txt
```

---

### Step 3: Run Tests Locally

```powershell
# Run all tests
pytest test_app.py -v

# Run with coverage
pytest test_app.py -v --cov=app --cov-report=term-missing
```

**Expected output:** All 13 tests pass ✅

---

### Step 4: Run the App

```powershell
python app.py
```

**Test locally:** `curl http://localhost:5000`

---

### Step 5: Make Changes

**Example: Add a new endpoint**

```python
# Add to app.py
@app.route("/todos/<int:todo_id>/note", methods=["POST"])
def add_note_to_todo(todo_id):
    todo = next((t for t in todos if t["id"] == todo_id), None)
    if not todo:
        return jsonify({"error": "Todo not found"}), 404
    
    data = request.get_json()
    todo["notes"] = data.get("notes", "")
    return jsonify(todo), 200
```

**Add test:**

```python
# Add to test_app.py
def test_add_note_to_todo(client):
    create_response = client.post("/todos", json={"title": "Test"})
    todo_id = create_response.get_json()["id"]
    
    response = client.post(f"/todos/{todo_id}/note", 
                          json={"notes": "Important!"})
    assert response.status_code == 200
    assert response.get_json()["notes"] == "Important!"
```

---

### Step 6: Push to GitHub

```bash
git add .
git commit -m "feat: add note endpoint"
git push origin main
```

**Pipeline automatically runs:**
1. ✅ Lint (flake8)
2. ✅ Test (pytest)
3. ✅ Build (Docker)
4. ✅ Publish (GHCR)
5. ✅ Deploy (Docker Compose)

---

### Step 7: Verify Deployment

```bash
# Check GitHub Actions tab to see pipeline progress
# Once deployed, test the new endpoint:

curl -X POST http://localhost:5000/todos/1/note \
  -H "Content-Type: application/json" \
  -d '{"notes": "This is important"}'
```

---

## CI/CD Pipeline Explanation

### Pipeline Stages

#### Stage 1: Lint (flake8)
**What:** Checks Python code style  
**Fails on:** PEP 8 violations, syntax errors, unused imports  
**Runs:** Always first

```yaml
flake8 app.py test_app.py --max-line-length=100
```

---

#### Stage 2: Test (pytest)
**What:** Runs unit tests and measures coverage  
**Fails on:** Test failures or coverage < 80%  
**Depends on:** Lint passes

```yaml
pytest test_app.py -v --cov=app --cov-report=term-missing --cov-fail-under=80
```

---

#### Stage 3: Build (Docker)
**What:** Creates Docker image  
**Fails on:** Build error or smoke test fails  
**Depends on:** Tests pass

```yaml
docker build -t devops-flask-app:latest .
docker run --rm -p 5000:5000 devops-flask-app:latest &
curl -f http://localhost:5000/health  # smoke test
```

---

#### Stage 4: Publish (GHCR)
**What:** Uploads Docker image to GitHub Container Registry  
**Fails on:** Registry login fails  
**Depends on:** Build passes  
**Only on:** main branch

```yaml
docker tag devops-flask-app:latest ghcr.io/user/devops-flask-app:latest
docker push ghcr.io/user/devops-flask-app:latest
```

---

#### Stage 5: Deploy (Docker Compose)
**What:** Starts the application in production  
**Fails on:** Container fails to start or health check fails  
**Depends on:** Publish passes  
**Only on:** main branch

```yaml
docker-compose up -d --build
sleep 10
curl -f http://localhost:5000/health
```

---

### Pipeline Triggers

| Event                   | Runs             | Deploys |
|-------------------------|------------------|---------|
| Push to `main`          | ✅ All 5 stages  | ✅ Yes  |
| Push to `develop`       | ✅ First 3 only  | ❌ No   |
| Pull Request to `main`  | ✅ First 3 only  | ❌ No   |
| Push to feature branch  | ❌ None          | ❌ No   |

---

### Fail-Fast Principle

If any stage fails, later stages are skipped:

```
Lint Fails
  ↓
❌ Pipeline stops
❌ Test, Build, Publish, Deploy skipped
❌ Developer notified via email
```

This saves time and resources by catching problems early.

---

### GitHub Actions Dashboard

**To view pipeline runs:**

1. Go to your repo: `github.com/sanskrutigade/devops-pipeline-project`
2. Click **Actions** tab
3. Click on any workflow run
4. See each stage: ✅ Passed, ❌ Failed, ⏭️ Skipped

---

## Troubleshooting

### Issue 1: Port 5000 Already in Use

**Problem:** `Address already in use`

**Solution:**
```powershell
# Find process using port 5000
netstat -ano | findstr :5000

# Kill process (replace PID with actual number)
taskkill /PID 12345 /F

# Or use different port
python -c "from app import app; app.run(port=8000)"
```

---

### Issue 2: Dependencies Won't Install

**Problem:** `ModuleNotFoundError: No module named 'flask'`

**Solution:**
```powershell
# Upgrade pip first
python -m pip install --upgrade pip

# Install requirements with verbose output
pip install -r requirements.txt -v

# Or install individually
pip install flask==3.0.3
pip install pytest==8.2.2
```

---

### Issue 3: Tests Fail with "Cannot import app"

**Problem:** `ImportError: cannot import name 'app' from app`

**Solution:**
```powershell
# Ensure you're in the project root
cd D:\Devops

# Verify app.py exists and is valid
python -m py_compile app.py

# Run tests from project root
pytest test_app.py -v
```

---

### Issue 4: Docker Build Fails

**Problem:** `docker: command not found` or `Cannot connect to Docker daemon`

**Solution:**
```powershell
# Verify Docker is installed and running
docker --version

# Start Docker Desktop (Windows)
# Or check Docker daemon status (Linux)
sudo systemctl status docker

# If daemon is stopped, start it
sudo systemctl start docker
```

---

### Issue 5: 404 Error When Accessing API

**Problem:** `curl: (7) Failed to connect to localhost:5000`

**Solution:**
```powershell
# Verify app is running
# (check terminal for "Running on http://127.0.0.1:5000")

# If not running, start it
python app.py

# Test with correct URL
curl http://127.0.0.1:5000/
curl http://localhost:5000/

# Test health endpoint
curl http://localhost:5000/health
```

---

## Quick Reference Card

### Running the App
```powershell
python app.py
```

### Testing
```powershell
pytest test_app.py -v
```

### Code Quality
```powershell
flake8 app.py test_app.py --max-line-length=100
```

### Creating a To-Do
```powershell
curl -X POST http://localhost:5000/todos \
  -H "Content-Type: application/json" \
  -d '{"title": "My Task", "description": "Details"}'
```

### Getting All To-Dos
```powershell
curl http://localhost:5000/todos
```

### Updating a To-Do
```powershell
curl -X PUT http://localhost:5000/todos/1 \
  -H "Content-Type: application/json" \
  -d '{"completed": true}'
```

### Deleting a To-Do
```powershell
curl -X DELETE http://localhost:5000/todos/1
```

---

## Summary

This project demonstrates:

✅ **Modern API design** (REST principles, proper status codes)  
✅ **Test-driven development** (13 tests, 80%+ coverage)  
✅ **Code quality** (linting, style enforcement)  
✅ **Containerization** (Docker for portability)  
✅ **Automation** (GitHub Actions CI/CD)  
✅ **Production readiness** (health checks, versioning, error handling)

It's production-grade code suitable for **real deployment** while remaining **educational and easy to understand**.

---

## Contact & Support

For questions about this project, refer to:
- `README.md` - Quick start guide
- `PIPELINE.md` - CI/CD details
- `ARCHITECTURE.md` - System design
- GitHub Issues - Report problems

---

**Happy Coding! 🚀**
