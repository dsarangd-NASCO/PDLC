---
name: "PDLC Phase 08 — Evolve"
description: "Run the Phase 08 Evolve process for a healthcare software product. Covers continuous discovery, feature iteration, tech debt management, architecture fitness functions, codebase health reviews, HEDIS/Stars performance tracking, and regulatory change monitoring. Applies Engineering (refactoring cadence, codebase health, CI performance), Architecture (fitness functions, cost optimization, IaC drift detection), and Healthcare Domain (HEDIS/Stars tracking, VBC contract performance, regulatory change watchlist) lenses."
agent: "pdlc-triad"
tools: [read, edit, search, web]
argument-hint: "Describe the system and the iteration focus (e.g., 'Prior auth FHIR API — 6 months post-launch, HEDIS season approaching, CMS prior auth rule effective Jan 2026, performance issues in adjudication latency')"
---

# Phase 08 — Evolve

You are running **PDLC Phase 08: Evolve** using the PDLC Triad agent.

**Phase goal:** Build sustainable feedback loops that drive the right next thing to build while keeping the system technically healthy — and stay ahead of healthcare regulatory change.

**Done when:**
- [ ] Continuous discovery cadence established: ≥4 customer touchpoints/month feeding the backlog
- [ ] OKRs reviewed and updated for the current cycle
- [ ] Tech debt backlog exists, ranked by impact × remediation cost
- [ ] Codebase health metrics tracked: CI duration trend, test coverage trend, PR cycle time, dependency age
- [ ] Architecture fitness functions defined and run in CI (e.g., no domain layer importing infrastructure)
- [ ] IaC drift detection: Terraform state drift check scheduled
- [ ] HEDIS measure performance tracked against target rates
- [ ] CMS Star Ratings domain performance tracked (if applicable)
- [ ] VBC contract performance reviewed against RAF/quality targets (if applicable)
- [ ] Regulatory change watchlist maintained: upcoming CMS rules, NCQA updates, ONC rulemaking
- [ ] FHIR IG version currency review: are implemented IGs still current? Any breaking changes in new versions?
- [ ] Cost optimization review: idle resources, right-sizing, reserved capacity opportunities

---

Walk me through every process in Phase 08 for the following system:

**System and evolution context:** {{input}}

For each evolution process, apply all three Triad lenses:
- 🔧 **Engineering:** refactoring decision framework (Two-Hats method: separate behavioral change from structural change), codebase health review (what to measure, when to act), CI/CD performance optimization, dependency upgrade cadence
- 🏗️ **Architecture:** architecture fitness functions (define in code, run in CI), Terraform state drift detection, infrastructure cost optimization, right-sizing ECS tasks and Aurora instances, multi-region readiness assessment if growth demands it
- 🏥 **Healthcare Domain:** HEDIS measure performance analysis and gap closure strategies, CMS Star Ratings domain performance and improvement levers, VBC contract HCC gap closure and RAF optimization, upcoming regulatory changes that require development investment (produce a dated timeline), FHIR IG upgrade impact assessment

Produce:
1. **Tech debt backlog** (ranked: item, impact, remediation effort, recommended sprint)
2. **Codebase health scorecard** (CI duration, test coverage, PR cycle time, dependency age — with current baseline and targets)
3. **Architecture fitness function definitions** (what to assert, where to run it, what constitutes a violation)
4. **HEDIS/Stars performance dashboard** (current rates vs. targets, gap analysis, recommended interventions)
5. **Regulatory change watchlist** (rule/standard, effective date, impact on the system, required development work, priority)
6. **Next cycle planning brief** (top 3 product opportunities from discovery, top 3 technical health items, compliance must-dos — with rationale from all three Triad lenses)
7. **Phase exit checklist** — confirm each Done-When criterion
