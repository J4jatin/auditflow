# AuditFlow — Internal Process Intelligence Dashboard

> A full-stack web application for managing and visualising internal audit processes — built with **Angular 21** (frontend) and **Python FastAPI** (backend), backed by **SQLite**.

![AuditFlow Dashboard](https://img.shields.io/badge/Angular-21-red?style=flat-square&logo=angular)
![FastAPI](https://img.shields.io/badge/FastAPI-0.110-green?style=flat-square&logo=fastapi)
![Python](https://img.shields.io/badge/Python-3.14-blue?style=flat-square&logo=python)
![SQLite](https://img.shields.io/badge/SQLite-3-lightblue?style=flat-square&logo=sqlite)

---

## Overview

AuditFlow is a production-style internal tooling dashboard that mirrors the kind of web applications used by corporate audit and compliance departments. It demonstrates full-stack development across the entire stack — from RESTful API design and relational database management to reactive Angular UI and real-time data visualisation.

**Built as a portfolio project to demonstrate:**
- Angular 21 standalone component architecture
- Python FastAPI REST API with SQLite persistence
- Real-time dashboard with KPI cards and visual charts
- Clean separation of concerns across frontend and backend
- Proxy-based local development setup

---

## Features

- **KPI Dashboard** — Live stat cards showing Total, Open, In Progress, Completed, and High Risk audit counts
- **Department Bar Chart** — Visual risk-coded chart showing audit distribution across departments
- **Audit Records Table** — Filterable table with colour-coded status and risk-level badges
- **Create Audit** — Form to add new audit records with full field validation
- **Delete Audit** — One-click record removal with instant UI refresh
- **REST API** — Full CRUD endpoints via FastAPI with automatic OpenAPI documentation

---

## Tech Stack

| Layer | Technology |
|---|---|
| Frontend | Angular 21, TypeScript, CSS |
| Backend | Python 3.14, FastAPI |
| Database | SQLite (via Python `sqlite3`) |
| HTTP | Native Fetch API |
| Dev Server | Angular CLI + Vite proxy |
| Deployment | Vercel (frontend) · Railway (backend) |

---

## Project Structure

```
auditflow/
├── backend/
│   ├── main.py          # FastAPI app — routes, models, DB logic
│   └── auditflow.db     # SQLite database (auto-created on first run)
├── frontend/
│   ├── proxy.conf.json  # Dev proxy config — forwards /audits, /stats to backend
│   └── src/
│       └── app/
│           ├── app.ts           # Root component — data fetching, state, handlers
│           ├── app.html         # Dashboard template — stats, chart, table, form
│           ├── app.css          # Component styles
│           ├── app.config.ts    # Angular providers
│           └── audit.ts         # AuditService — fetch-based API client
└── README.md
```

---

## Getting Started

### Prerequisites
- Python 3.10+
- Node.js 18+
- Angular CLI (`npm install -g @angular/cli`)

### 1. Start the Backend

```bash
cd backend
pip install fastapi uvicorn
python -m uvicorn main:app --reload
```

Backend runs at `http://localhost:8000`
Auto-generated API docs: `http://localhost:8000/docs`

### 2. Start the Frontend

```bash
cd frontend
npm install
ng serve --proxy-config proxy.conf.json
```

Frontend runs at `http://localhost:4200`

---

## API Reference

| Method | Endpoint | Description |
|---|---|---|
| GET | `/audits` | Fetch all audit records |
| POST | `/audits` | Create a new audit record |
| PUT | `/audits/{id}` | Update an existing record |
| DELETE | `/audits/{id}` | Delete a record |
| GET | `/stats` | Fetch dashboard KPI counts |

Full interactive docs available at `/docs` when backend is running.

---

## Database Schema

```sql
CREATE TABLE audits (
    id          INTEGER PRIMARY KEY AUTOINCREMENT,
    title       TEXT NOT NULL,
    department  TEXT NOT NULL,
    status      TEXT DEFAULT 'Open',
    risk_level  TEXT DEFAULT 'Low',
    due_date    TEXT,
    assigned_to TEXT
);
```

---

## Design Decisions

**Why native `fetch()` over Angular HttpClient?**
Angular 21 introduced changes to how `HttpClient` is provided in standalone applications. For reliability and simplicity in a portfolio context, the service layer uses the native browser `fetch()` API directly — paired with `ChangeDetectorRef` to ensure Angular's change detection picks up async state updates correctly.

**Why SQLite?**
SQLite requires zero external infrastructure — the database is a single file created automatically on first run. This makes the project immediately runnable without any database setup, which is ideal for both development and demonstration purposes.

**Why a proxy config?**
The Angular dev server proxies `/audits` and `/stats` requests to `localhost:8000`, avoiding CORS issues in development. In production, the backend URL is configured directly.

---

## Author

**Jattin Shah**
M.Sc. Applied AI — Technische Universität Dresden
[GitHub](https://github.com/J4jatin) · [LinkedIn](https://linkedin.com/in/jattin-shah)
