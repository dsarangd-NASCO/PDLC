---
name: "PDLC Phase 01 — Discover"
description: "Run the Phase 01 Discover process for a healthcare software product. Produces a validated problem statement, customer segment definition, ranked opportunity list, and phase exit decision. Applies Engineering (feasibility), Architecture (technical constraints), and Healthcare Domain (regulatory, payer/provider workflows) lenses."
tools: [read, search, web]
argument-hint: "Describe the product idea or hypothesis (e.g., 'A FHIR-based prior authorization platform for specialty care providers')"
---

# Phase 01 — Discover

You are running **PDLC Phase 01: Discover** using the PDLC Triad agent.

**Phase goal:** Find a problem worth solving for a specific group of customers, and gather enough evidence that it is real, painful, and addressable to justify building something.

> **If the product hypothesis below is unclear, incomplete, or contradictory, ask clarifying questions before proceeding. Do not make assumptions about missing context.**

**Done when:**
- [ ] Target customer segment defined in one sentence with disqualifying criteria
- [ ] At least 10 customer interviews completed or planned, with evidence captured
- [ ] Problem statement written in one sentence backed by direct evidence
- [ ] Riskiest assumption identified with a test plan
- [ ] Ranked opportunity list produced (not a feature list)
- [ ] Feasibility risk assessed by engineering
- [ ] Healthcare regulatory and compliance landscape documented
- [ ] Phase exit decision written (proceed / pivot / kill)

---

Walk me through every process in Phase 01 for the following product:

**Product hypothesis:** {{input}}

For each process, apply all three Triad lenses in the order below. Lead with the lens most relevant to the current process step, then add the other two. Each lens should build on or qualify the others — do not treat them as independent parallel sections.

- 🔧 **Engineering:** technical feasibility, API availability, data access constraints
- 🏗️ **Architecture:** infrastructure pre-requisites, integration patterns, scalability constraints
- 🏥 **Healthcare Domain:** which payer/provider workflows are involved, applicable regulations (HIPAA, CMS Interoperability, 21st Century Cures), FHIR applicability, HEDIS/Stars relevance

At the end, produce:
1. The one-sentence segment definition
2. The validated problem statement (or mark as hypothesis requiring validation)
3. The assumption map (top 5 riskiest assumptions ranked by risk × ease-to-test)
4. The ranked opportunity list
5. The phase exit checklist — confirm each Done-When criterion
