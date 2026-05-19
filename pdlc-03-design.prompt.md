---
name: "PDLC Phase 03 — Design"
description: "Run the Phase 03 Design process for a healthcare software product. Produces system architecture doc, ADRs, FHIR resource mapping, data model, API contracts, and HIPAA control mapping. Applies Engineering (API contracts, domain model), Architecture (AWS topology, Terraform modules), and Healthcare Domain (FHIR IG, HIPAA controls, HIE patterns) lenses."
agent: "pdlc-triad"
tools: [read, search, web]
argument-hint: "Describe the system being designed (e.g., 'Claims adjudication service: ingests 837P/I, validates, adjudicates, produces 835, deployed on ECS/AWS with FHIR R4 ExplanationOfBenefit output')"
---

# Phase 03 — Design

You are running **PDLC Phase 03: Design** using the PDLC Triad agent.

**Phase goal:** Make the major technical and UX decisions before writing production code.

**Done when:**
- [ ] System architecture document written (components, data flow, deployment topology)
- [ ] At least one ADR written for each significant architectural decision
- [ ] FHIR resource mapping complete (source data → FHIR resource + field)
- [ ] Data model drafted (ERD or schema outline)
- [ ] API contracts defined (REST endpoints or FHIR operations, request/response shapes)
- [ ] HIPAA control mapping: which controls apply to which system components
- [ ] AWS resource inventory: all services needed, with Terraform module plan
- [ ] Naming conventions applied to all proposed resource names
- [ ] Test plan skeleton: test types, coverage targets, compliance test cases
- [ ] All ADRs cover: context, decision, alternatives, consequences, healthcare compliance impact

---

Walk me through every process in Phase 03 for the following system:

**System to design:** {{input}}

For each design process, apply all three Triad lenses:
- 🔧 **Engineering:** API contract design (REST/FHIR), domain model (Clean Architecture layering), test plan skeleton, integration patterns
- 🏗️ **Architecture:** AWS service selection and topology, ECS task definitions, Terraform module boundaries, naming convention validation, security groups, VPC design
- 🏥 **Healthcare Domain:** FHIR resource selection and profile conformance (US Core, Da Vinci IGs), HL7 v2.x → FHIR mapping where applicable, HIPAA control mapping, HIE integration pattern

Produce the following artifacts:
1. **System Architecture Document** (components, data flow diagram in text, AWS resource map, FHIR integration points, HIPAA controls)
2. **FHIR Resource Mapping table** (source field → FHIR resource → element → datatype → cardinality → validation rule)
3. **ADRs** — one per significant decision (minimum: data store, API style, FHIR IG selection, authentication pattern, async vs. sync)
4. **AWS resource inventory** with proposed names (validated against naming convention and length limits)
5. **Test plan skeleton** (test types, coverage targets, HIPAA compliance test cases)
6. **Phase exit checklist** — confirm each Done-When criterion
