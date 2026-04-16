# 🚀 DevOps Pipeline Project

[![CI/CD Pipeline](https://github.com/sanskrutigade/devops-pipeline-project/actions/workflows/ci-cd.yml/badge.svg)](https://github.com/sanskrutigade/devops-pipeline-project/actions/workflows/ci-cd.yml)

> A college-level DevOps CI/CD pipeline demonstration using Python (Flask), Docker, and GitHub Actions.

---

## 📌 Project Overview

This project demonstrates a complete DevOps pipeline for a **To-Do REST API** built with Python Flask. It covers version control, automated testing, code quality checks, containerization, and deployment — all orchestrated through a CI/CD pipeline.

---

## 🏗️ Tech Stack

| Layer            | Tool/Technology     |
|------------------|---------------------|
| Application      | Python + Flask      |
| Testing          | pytest              |
| Code Quality     | flake8 (linting)    |
| Containerization | Docker              |
| Orchestration    | Docker Compose      |
| CI/CD Pipeline   | GitHub Actions      |
| Version Control  | Git + GitHub        |

---

## 📁 Project Structure

```
devops-pipeline-project/
├── app/
│   ├── src/
│   │   └── app.py                  # Flask application (copied from root)
│   ├── requirements.txt            # Python dependencies (copied from root)
│   └── Dockerfile                  # Container definition
├── app.py                          # Flask application (main)
├── test_app.py                     # Unit tests
├── requirements.txt                # Python dependencies
├── ci-cd.yml                       # GitHub Actions CI/CD pipeline
├── docker-compose.yml              # Multi-container setup
├── ARCHITECTURE.md                 # System architecture
├── SETUP.md                        # Setup instructions
├── PIPELINE.md                     # Pipeline explanation
├── devops-agent.md                 # DevOps agent role definitions
├── pipeline-skills.md              # Reusable pipeline skills
├── requirements.md                 # Project requirements
├── strategy.md                     # Pipeline strategy
└── README.md                       # This file
```

---

## ⚡ Quick Start

### Prerequisites
- Python 3.11+
- Docker & Docker Compose
- Git

### Run Locally (without Docker)

```bash
pip install -r requirements.txt
python app.py
```

Visit: `http://localhost:5000`

### Run with Docker Compose

```bash
docker-compose up --build
```

Visit: `http://localhost:5000`

### Run Tests

```bash
pip install -r requirements.txt
pytest test_app.py -v
```

---

## 🔗 API Endpoints

| Method | Endpoint        | Description              |
|--------|-----------------|--------------------------|
| GET    | `/`             | Welcome message          |
| GET    | `/health`       | Health check status      |
| GET    | `/info`         | App version and metadata |
| GET    | `/todos`        | List all to-dos          |
| POST   | `/todos`        | Create a new to-do       |
| GET    | `/todos/:id`    | Get a specific to-do     |
| PUT    | `/todos/:id`    | Update a to-do           |
| DELETE | `/todos/:id`    | Delete a to-do           |

---

## 📌 Usage Examples

### Create a To-Do
```bash
curl -X POST http://localhost:5000/todos \
  -H "Content-Type: application/json" \
  -d '{"title": "Build DevOps pipeline", "description": "Complete the project"}'
```

### List all To-Dos
```bash
curl http://localhost:5000/todos
```

### Get a specific To-Do
```bash
curl http://localhost:5000/todos/1
```

### Update a To-Do
```bash
curl -X PUT http://localhost:5000/todos/1 \
  -H "Content-Type: application/json" \
  -d '{"title": "Updated title", "completed": true}'
```

### Delete a To-Do
```bash
curl -X DELETE http://localhost:5000/todos/1
```

---

---

## 🔄 CI/CD Pipeline Stages

```
Push to GitHub
     │
     ▼
┌─────────────┐
│  1. Lint    │  ← flake8 checks code style
└──────┬──────┘
       │
       ▼
┌─────────────┐
│  2. Test    │  ← pytest runs unit tests
└──────┬──────┘
       │
       ▼
┌─────────────┐
│  3. Build   │  ← Docker image is built
└──────┬──────┘
       │
       ▼
┌─────────────┐
│  4. Deploy  │  ← Container deployed via Docker Compose
└─────────────┘
```

---

## 👨‍💻 Author

College DevOps Mini Project — Demonstrating CI/CD best practices with Python and Docker.
