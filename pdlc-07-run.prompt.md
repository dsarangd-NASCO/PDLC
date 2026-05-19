---
name: "PDLC Phase 07 — Run"
description: "Run the Phase 07 Run process for a healthcare software product. Covers SLO definition, observability setup (CloudWatch, X-Ray), alerting, on-call rotation, incident management, postmortem process, and healthcare-specific operational concerns (PHI breach detection, audit log monitoring, care continuity SLOs). Applies Engineering (SLIs/SLOs, error budgets, postmortem culture), Architecture (CloudWatch, X-Ray, auto-scaling, cost), and Healthcare Domain (PHI breach detection, audit log retention, uptime for care continuity) lenses."
agent: "pdlc-triad"
tools: [read, edit, search]
argument-hint: "Describe the system in production (e.g., 'Prior authorization FHIR API — ECS on EC2, Aurora, processing 5,000 auth requests/day, 30+ provider organizations connected')"
---

# Phase 07 — Run

You are running **PDLC Phase 07: Run** using the PDLC Triad agent.

**Phase goal:** Keep the system reliably available for patients and providers while detecting and responding to incidents — including PHI-related incidents — before they become breaches.

**Done when:**
- [ ] SLIs defined (what is measured) and SLOs set (what level is acceptable) for all critical user journeys
- [ ] Error budgets calculated from SLOs; burn rate alerts configured
- [ ] CloudWatch dashboards created: golden signals (latency, traffic, errors, saturation) per service
- [ ] X-Ray distributed tracing active; sampling configured
- [ ] Alerting configured: P1 alerts (page), P2 alerts (ticket), P3 alerts (weekly review)
- [ ] On-call rotation defined: who is on-call, rotation cadence, escalation path
- [ ] Incident response process documented: severity levels, response time SLAs, communication templates
- [ ] Postmortem process defined: blameless, published within 5 business days of P1
- [ ] PHI breach detection alerts: anomalous PHI access volume, failed access patterns, unexpected PHI egress
- [ ] Audit log monitoring: alerts on audit log gaps or tampering
- [ ] Audit log retention verified: ≥6 years, immutable storage confirmed
- [ ] Auto-scaling policies tested under load
- [ ] Runbooks for all P1 scenarios written and accessible to on-call

---

Walk me through every process in Phase 07 for the following system:

**System in production:** {{input}}

For each operational process, apply all three Triad lenses:
- 🔧 **Engineering:** SLI/SLO/error budget design, on-call process, postmortem template and culture, incident severity classification, runbook authoring standards
- 🏗️ **Architecture:** CloudWatch metrics and alarms configuration, X-Ray trace sampling, auto-scaling policy design, cost anomaly alerts, multi-AZ failover verification, backup and restore testing
- 🏥 **Healthcare Domain:** PHI breach detection alert design (what patterns indicate a breach vs. normal access), audit log monitoring and gap detection, care continuity SLOs (what downtime is clinically acceptable), HHS/OCR breach reporting trigger criteria, HIPAA §164.310 physical safeguards for cloud environments

Produce:
1. **SLO document** (SLIs, targets, error budget, burn rate alert thresholds — one per critical user journey)
2. **CloudWatch alarm specification** (metric, threshold, period, evaluation periods, alarm action — for all P1 and P2 scenarios)
3. **PHI breach detection alert rules** (what to monitor, what constitutes anomalous behavior, notification path)
4. **Incident severity matrix** (P1–P4 definitions, response time SLAs, communication requirements)
5. **On-call runbook template** pre-filled for the top 3 most likely P1 scenarios for this system
6. **Postmortem template** (including PHI exposure assessment section)
7. **Phase exit checklist** — confirm each Done-When criterion
