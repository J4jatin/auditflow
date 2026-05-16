from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
from typing import Optional
import sqlite3

app = FastAPI(title="AuditFlow API")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"],
)

def get_db():
    conn = sqlite3.connect("auditflow.db")
    conn.row_factory = sqlite3.Row
    return conn

def init_db():
    conn = get_db()
    conn.execute("""
        CREATE TABLE IF NOT EXISTS audits (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            title TEXT NOT NULL,
            department TEXT NOT NULL,
            status TEXT DEFAULT 'Open',
            risk_level TEXT DEFAULT 'Low',
            due_date TEXT,
            assigned_to TEXT
        )
    """)
    count = conn.execute("SELECT COUNT(*) FROM audits").fetchone()[0]
    if count == 0:
        sample_data = [
            ("Q2 Financial Review", "Finance", "In Progress", "High", "2026-06-15", "Anna M."),
            ("IT Security Audit", "IT", "Open", "Critical", "2026-06-30", "Klaus B."),
            ("HR Compliance Check", "HR", "Completed", "Low", "2026-05-01", "Sarah K."),
            ("Supplier Audit", "Procurement", "Open", "Medium", "2026-07-10", "Tom R."),
            ("Data Privacy Review", "Legal", "In Progress", "High", "2026-06-20", "Maria S."),
        ]
        conn.executemany(
            "INSERT INTO audits (title, department, status, risk_level, due_date, assigned_to) VALUES (?, ?, ?, ?, ?, ?)",
            sample_data
        )
        conn.commit()
    conn.close()

init_db()

class AuditModel(BaseModel):
    title: str
    department: str
    status: str = "Open"
    risk_level: str = "Low"
    due_date: Optional[str] = None
    assigned_to: Optional[str] = None

@app.get("/stats")
def get_stats():
    conn = get_db()
    total = conn.execute("SELECT COUNT(*) FROM audits").fetchone()[0]
    open_count = conn.execute("SELECT COUNT(*) FROM audits WHERE status='Open'").fetchone()[0]
    in_progress = conn.execute("SELECT COUNT(*) FROM audits WHERE status='In Progress'").fetchone()[0]
    completed = conn.execute("SELECT COUNT(*) FROM audits WHERE status='Completed'").fetchone()[0]
    high_risk = conn.execute("SELECT COUNT(*) FROM audits WHERE risk_level IN ('High','Critical')").fetchone()[0]
    conn.close()
    return {"total": total, "open": open_count, "in_progress": in_progress, "completed": completed, "high_risk": high_risk}

@app.get("/audits")
def get_audits():
    conn = get_db()
    audits = conn.execute("SELECT * FROM audits").fetchall()
    conn.close()
    return [dict(a) for a in audits]

@app.post("/audits")
def create_audit(audit: AuditModel):
    conn = get_db()
    cursor = conn.execute(
        "INSERT INTO audits (title, department, status, risk_level, due_date, assigned_to) VALUES (?,?,?,?,?,?)",
        (audit.title, audit.department, audit.status, audit.risk_level, audit.due_date, audit.assigned_to)
    )
    conn.commit()
    new_id = cursor.lastrowid
    conn.close()
    return {"id": new_id, **audit.model_dump()}

@app.put("/audits/{audit_id}")
def update_audit(audit_id: int, audit: AuditModel):
    conn = get_db()
    conn.execute(
        "UPDATE audits SET title=?,department=?,status=?,risk_level=?,due_date=?,assigned_to=? WHERE id=?",
        (audit.title, audit.department, audit.status, audit.risk_level, audit.due_date, audit.assigned_to, audit_id)
    )
    conn.commit()
    conn.close()
    return {"message": "Updated"}

@app.delete("/audits/{audit_id}")
def delete_audit(audit_id: int):
    conn = get_db()
    conn.execute("DELETE FROM audits WHERE id=?", (audit_id,))
    conn.commit()
    conn.close()
    return {"message": "Deleted"}