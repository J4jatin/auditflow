import { Component, OnInit, inject, ChangeDetectorRef } from '@angular/core';
import { CommonModule } from '@angular/common';
import { FormsModule } from '@angular/forms';
import { AuditService, Audit, Stats } from './audit';

@Component({
  selector: 'app-root',
  standalone: true,
  imports: [CommonModule, FormsModule],
  templateUrl: './app.html',
  styleUrl: './app.css'
})
export class App implements OnInit {
  private auditService = inject(AuditService);
  private cdr = inject(ChangeDetectorRef);

  audits: Audit[] = [];
  stats: Stats = { total: 0, open: 0, in_progress: 0, completed: 0, high_risk: 0 };

  showForm = false;
  newAudit: Audit = {
    title: '',
    department: '',
    status: 'Open',
    risk_level: 'Low',
    due_date: '',
    assigned_to: ''
  };

  constructor() {}

  ngOnInit() {
    this.loadData();
  }

  async loadData() {
    try {
      this.audits = await this.auditService.getAudits();
      this.stats = await this.auditService.getStats();
      this.cdr.detectChanges();
    } catch (err) {
      console.error('Error loading data:', err);
    }
  }

  async addAudit() {
    try {
      await this.auditService.createAudit(this.newAudit);
      await this.loadData();
      this.showForm = false;
      this.newAudit = { title: '', department: '', status: 'Open', risk_level: 'Low', due_date: '', assigned_to: '' };
    } catch (err) {
      console.error('Error adding audit:', err);
    }
  }

  async deleteAudit(id: number) {
    try {
      await this.auditService.deleteAudit(id);
      await this.loadData();
    } catch (err) {
      console.error('Error deleting audit:', err);
    }
  }

  getRiskClass(risk: string): string {
    const map: any = { 'Critical': 'critical', 'High': 'high', 'Medium': 'medium', 'Low': 'low' };
    return map[risk] || 'low';
  }

  getStatusClass(status: string): string {
    const map: any = { 'Open': 'open', 'In Progress': 'in-progress', 'Completed': 'completed' };
    return map[status] || 'open';
  }
}
