# 🚀 DevOps Pipeline Project

> A college-level DevOps CI/CD pipeline demonstration using Python (Flask), Docker, and GitHub Actions.

---

## 📌 Project Overview

This project demonstrates a complete DevOps pipeline for a simple Python Flask REST API. It covers version control, automated testing, code quality checks, containerization, and deployment — all orchestrated through a CI/CD pipeline.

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
│   │   └── app.py                  # Flask application
│   ├── tests/
│   │   └── test_app.py             # Unit tests
│   ├── requirements.txt            # Python dependencies
│   └── Dockerfile                  # Container definition
├── .github/
│   └── workflows/
│       └── ci-cd.yml               # GitHub Actions CI/CD pipeline
├── docker-compose.yml              # Multi-container setup
├── docs/
│   ├── ARCHITECTURE.md             # System architecture
│   ├── SETUP.md                    # Setup instructions
│   └── PIPELINE.md                 # Pipeline explanation
├── agents/
│   └── devops-agent.md             # DevOps agent role definitions
├── skills/
│   └── pipeline-skills.md          # Reusable pipeline skills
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
cd app
pip install -r requirements.txt
python src/app.py
```

Visit: `http://localhost:5000`

### Run with Docker Compose

```bash
docker-compose up --build
```

Visit: `http://localhost:5000`

### Run Tests

```bash
cd app
pip install -r requirements.txt
pytest tests/ -v
```

---

## 🔗 API Endpoints

| Method | Endpoint   | Description              |
|--------|------------|--------------------------|
| GET    | `/`        | Welcome message          |
| GET    | `/health`  | Health check status      |
| GET    | `/info`    | App version and metadata |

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
