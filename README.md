# TaskFlow API

TaskFlow API is a backend REST API that I'm building from scratch as part of my software engineering portfolio.

Rather than following a single tutorial, this project is being developed incrementally using professional software engineering practices such as Git version control, code reviews, documentation, testing, and iterative feature development.

The long-term goal is to build a production-style backend that supports volunteer and task management while demonstrating modern backend development skills.

---

## 🚧 Current Status

**Status:** Active Development

### Current Milestone

- ✅ Development environment configured
- ✅ FastAPI application initialized
- ✅ Dynamic routing implemented
- 🚧 Volunteer Management API (In Progress)

---

## ✨ Features

### Completed

- FastAPI project setup
- Interactive API documentation
- Root endpoint
- Dynamic greeting endpoints
- Multiple path parameters
- Git version control
- GitHub repository with SSH authentication

### In Progress

- Volunteer data models
- POST endpoints
- Request validation

### Planned

- Volunteer CRUD operations
- Task management
- SQLite database
- SQLAlchemy ORM
- Authentication & Authorization
- Docker support
- Automated testing
- CI/CD
- Cloud deployment

---

## 🛠 Tech Stack

### Backend

- Python 3.14
- FastAPI
- Uvicorn

### Development

- Git
- GitHub
- VS Code
- Homebrew

### Future Technologies

- SQLAlchemy
- SQLite
- Alembic
- Pytest
- Docker
- GitHub Actions
- Render / Railway / Azure

---

## 📂 Project Structure

```text
taskflow-api/
│
├── app/
│   ├── __init__.py
│   ├── main.py
│   └── models.py
│
├── .gitignore
├── README.md
└── requirements.txt
```

(Project structure will continue to evolve as new features are added.)

---

## 🚀 Getting Started

### Clone the repository

```bash
git clone git@github.com:pere9797/taskflow-api.git
```

### Enter the project

```bash
cd taskflow-api
```

### Create a virtual environment

```bash
python3 -m venv .venv
```

### Activate the virtual environment

macOS / Linux

```bash
source .venv/bin/activate
```

Windows

```powershell
.venv\Scripts\activate
```

### Install dependencies

```bash
pip install -r requirements.txt
```

### Start the development server

```bash
uvicorn app.main:app --reload
```

Open your browser to:

```
http://127.0.0.1:8000/docs
```

to explore the interactive Swagger documentation.

---

## 📡 Current API Endpoints

| Method | Endpoint | Description |
|---------|----------|-------------|
| GET | `/` | Returns API status information |
| GET | `/hello/{name}` | Returns a personalized greeting |
| GET | `/hello/{fname}/{lname}` | Returns a greeting using a full name |

---

## 📅 Project Roadmap

### Phase 1 – API Fundamentals

- [x] Development environment
- [x] GitHub workflow
- [x] FastAPI setup
- [x] Basic routing
- [x] Dynamic path parameters
- [ ] Volunteer model
- [ ] Volunteer CRUD API

### Phase 2 – Data Persistence

- [ ] SQLite database
- [ ] SQLAlchemy ORM
- [ ] Alembic migrations

### Phase 3 – Authentication

- [ ] User accounts
- [ ] Password hashing
- [ ] JWT Authentication
- [ ] Role-based authorization

### Phase 4 – Production Readiness

- [ ] Automated testing
- [ ] Docker
- [ ] CI/CD
- [ ] Logging
- [ ] Cloud deployment

---

## 🎯 Learning Objectives

This project is designed to strengthen my understanding of:

- REST API design
- Python backend development
- FastAPI
- Software architecture
- Git workflow
- Object-oriented programming
- Database design
- Authentication
- Testing
- Docker
- Cloud deployment

---

## 📈 Development Philosophy

This repository documents my progression as a software engineer.

Instead of building one large application all at once, every feature is designed, implemented, reviewed, committed, documented, and tested individually. This approach mirrors professional software engineering workflows and allows the project to evolve through small, meaningful milestones.

---

## 🔮 Future Features

- Volunteer management
- Task assignment
- Event scheduling
- User authentication
- Dashboard analytics
- Email notifications
- File uploads
- Audit logging

---

## 👨‍💻 Author

**Anthony Perez**

Software Engineering Portfolio Project

---

## 📄 License

This project is currently intended for educational and portfolio purposes.