---
name: "PDLC Phase 05 — Test"
description: "Run the Phase 05 Test process or generate a test plan for a healthcare software product. Covers the full test pyramid (unit, integration, contract, E2E), FHIR resource validation, HIPAA compliance test cases, EDI transaction testing, load and chaos testing, and IaC policy tests. Applies Engineering (test pyramid, coverage targets), Architecture (checkov, load testing), and Healthcare Domain (FHIR validation, HIPAA compliance cases, 837/835 EDI testing) lenses."
agent: "pdlc-triad"
tools: [read, edit, search, execute]
argument-hint: "Describe the system or feature to test (e.g., 'Test the claims adjudication service: 837P ingestion, eligibility check, adjudication, 835 output, FHIR EoB endpoint')"
---

# Phase 05 — Test

You are running **PDLC Phase 05: Test** using the PDLC Triad agent.

**Phase goal:** Build an automated test suite that proves the system works, keeps working, and meets healthcare compliance requirements.

**Done when:**
- [ ] Test pyramid implemented: unit → integration → contract → E2E
- [ ] Unit test coverage ≥80% for domain layer (tracked in CI)
- [ ] Integration tests cover all external integrations (database, queues, FHIR server, clearinghouse)
- [ ] Contract tests in place for all internal service boundaries (consumer-driven contracts)
- [ ] E2E tests cover all critical user journeys (happy path + key failure paths)
- [ ] FHIR resource validation tests: all FHIR resources validated against the declared profile using `$validate`
- [ ] HIPAA compliance test cases: PHI masking, audit log emission, encryption verification
- [ ] EDI transaction tests: 837 parse/generate round-trip, 835 parse, 270/271 eligibility
- [ ] IaC policy tests: `checkov` passing on all Terraform, no critical/high findings
- [ ] Load test baseline: 95th-percentile latency at expected peak load documented
- [ ] All quality gates configured in CI: no merge without green test suite

---

Generate a complete test plan and initial test case inventory for:

**System / feature:** {{input}}

For the test strategy, apply all three Triad lenses:
- 🔧 **Engineering:** test pyramid layers, coverage targets per layer, test tooling selection (e.g., pytest/Jest for unit, Testcontainers for integration, Pact for contracts, Playwright/Cypress for E2E), mutation testing recommendation
- 🏗️ **Architecture:** IaC policy tests with `checkov` (critical checks for PHI data stores, encryption, public access), load testing approach (k6, Locust, or Artillery), chaos engineering readiness (AWS FIS or manual failure injection)
- 🏥 **Healthcare Domain:** FHIR `$validate` test cases per resource type and profile, HIPAA compliance test matrix (PHI never in logs, audit log completeness, encryption at rest/in transit verification), EDI transaction test cases (837P/I/D round-trip, 835 parse, 270/271, X12 278 if prior auth), HEDIS data capture accuracy tests

Produce:
1. **Test strategy overview** (what to test, how, at which layer, with which tools)
2. **Test case inventory table** (test ID, layer, description, input, expected output, pass criteria, healthcare compliance relevance)
3. **HIPAA compliance test matrix** (one row per HIPAA control relevant to this system)
4. **FHIR validation test cases** (one per resource type/profile, with specific fields to validate)
5. **CI quality gate configuration** (which tests run on MR vs. on merge to `main`)
6. **Phase exit checklist** — confirm each Done-When criterion
