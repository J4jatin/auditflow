import { Injectable } from '@angular/core';

export interface Audit {
  id?: number;
  title: string;
  department: string;
  status: string;
  risk_level: string;
  due_date: string;
  assigned_to: string;
}

export interface Stats {
  total: number;
  open: number;
  in_progress: number;
  completed: number;
  high_risk: number;
}

@Injectable({ providedIn: 'root' })
export class AuditService {
  private api = 'https://auditflow-backend-nbx3.onrender.com';
  
  async getAudits(): Promise<Audit[]> {
    const res = await fetch(`${this.api}/audits`);
    return res.json();
  }

  async getStats(): Promise<Stats> {
    const res = await fetch(`${this.api}/stats`);
    return res.json();
  }

  async createAudit(audit: Audit): Promise<Audit> {
    const res = await fetch(`${this.api}/audits`, {
      method: 'POST',
      headers: { 'Content-Type': 'application/json' },
      body: JSON.stringify(audit)
    });
    return res.json();
  }

  async deleteAudit(id: number): Promise<void> {
    await fetch(`${this.api}/audits/${id}`, { method: 'DELETE' });
  }
}
