---
name: "PDLC Phase 02 — Plan"
description: "Run the Phase 02 Plan process for a healthcare software product. Produces a PRD, MVP scope, OKRs, technical roadmap, and compliance roadmap. Applies Engineering (estimation, dependencies), Architecture (runway, cost), and Healthcare Domain (regulatory timeline, PHI classification) lenses."
agent: "pdlc-triad"
tools: [read, search, web]
argument-hint: "Describe the validated problem and target outcome (e.g., 'Real-time prior authorization for specialty care — reduce auth turnaround from 3 days to <1 hour')"
---

# Phase 02 — Plan

You are running **PDLC Phase 02: Plan** using the PDLC Triad agent.

**Phase goal:** Decide what to build first and how you will measure success.

**Done when:**
- [ ] PRD written: problem, customer segment, success metrics, scope in/out
- [ ] MVP scope defined: smallest thing that tests the riskiest assumption
- [ ] OKRs set: 1 objective, 2–4 key results, measurable and time-boxed
- [ ] Technical roadmap: phase sequence with architecture dependencies called out
- [ ] Compliance roadmap: HIPAA, CMS Interoperability Rule, relevant CMS deadlines
- [ ] PHI data classification completed: what PHI the system will hold and process
- [ ] Build vs. buy decisions made for key components (clearinghouse, FHIR server, etc.)
- [ ] Team and tooling foundations confirmed

---

Walk me through every process in Phase 02 for the following product:

**Validated problem / product direction:** {{input}}

For each planning process, apply all three Triad lenses:
- 🔧 **Engineering:** effort estimation, technical dependencies, test strategy outline, CI/CD complexity
- 🏗️ **Architecture:** architecture runway needed, AWS service selection rationale, infrastructure cost estimate
- 🏥 **Healthcare Domain:** CMS/NCQA compliance deadlines that affect the roadmap, PHI data classification, FHIR IG selection, clearinghouse/HIE integration needs

Produce the following artifacts:
1. **PRD** (complete: problem, segment, metrics, scope in/out, open questions, healthcare compliance requirements)
2. **MVP scope** with explicit scope exclusions
3. **OKRs** (1 objective, 2–4 key results)
4. **Technical roadmap** (phase sequence, architecture milestones, compliance milestones)
5. **Build vs. buy decision table** for key components
6. **Phase exit checklist** — confirm each Done-When criterion
