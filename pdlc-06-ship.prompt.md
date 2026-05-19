---
name: "PDLC Phase 06 — Ship"
description: "Run the Phase 06 Ship process for a healthcare software product. Covers CI/CD pipeline finalization, container promotion strategy, Terraform apply to production, blue-green or canary deployment, BAA inventory, audit logging verification, and breach response plan. Applies Engineering (CI/CD, container promotion), Architecture (Terraform prod apply, WAF, blue-green), and Healthcare Domain (BAA inventory, HIPAA controls live, breach response) lenses."
agent: "pdlc-triad"
tools: [read, edit, search, execute]
argument-hint: "Describe the system being shipped and the target environment (e.g., 'First production deployment of the prior authorization FHIR API — ECS on EC2, Aurora PostgreSQL, deployed to AWS us-east-1')"
---

# Phase 06 — Ship

You are running **PDLC Phase 06: Ship** using the PDLC Triad agent.

**Phase goal:** Get working software to real users via a fully automated, repeatable deployment process, with all healthcare compliance controls active in production.

**Done when:**
- [ ] CI/CD pipeline fully automated: lint → test → build → push to ECR → Terraform plan (MR) → Terraform apply (merge to main) → deploy dev (auto) → deploy preprod (manual gate) → deploy prod (manual gate)
- [ ] Container promotion verified: same image SHA promoted dev → preprod → prod without rebuild
- [ ] ECR image tagging strategy in place and documented
- [ ] Terraform apply to production completed successfully, state stored in S3 with DynamoDB locking
- [ ] All AWS resource names comply with naming convention and length limits
- [ ] WAF active in front of all public-facing ALBs in production
- [ ] TLS 1.2+ enforced at ALB and API Gateway
- [ ] KMS encryption keys created and applied to all PHI data stores
- [ ] BAA inventory complete: every third-party vendor receiving PHI has a signed BAA
- [ ] Audit logging active and verified in production: PHI access events emitted and stored
- [ ] HIPAA §164.524 patient access workflow live or explicitly deferred with documented timeline
- [ ] Breach response plan written and distributed to the team
- [ ] Deployment runbook written with rollback steps
- [ ] GitLab branch protection and security scanning confirmed active on all repos

---

Walk me through every process in Phase 06 for the following system:

**System being shipped:** {{input}}

For each shipping process, apply all three Triad lenses:
- 🔧 **Engineering:** CI/CD pipeline stage-by-stage design, container tag promotion logic, auto-merge vs. manual gate decisions per environment, rollback strategy
- 🏗️ **Architecture:** Terraform production apply checklist, AWS resource name validation, WAF rule configuration, KMS key policy, VPC security group final review, blue-green vs. canary decision and implementation
- 🏥 **Healthcare Domain:** BAA inventory audit (list every vendor and BAA status), audit logging verification checklist, breach response plan template, patient access rights implementation status, CMS Interoperability API readiness if applicable

Produce:
1. **CI/CD pipeline specification** (complete stage-by-stage, with auto-merge rules and manual gates)
2. **Container promotion runbook** (tagging strategy, promotion commands, verification steps)
3. **BAA inventory table** (vendor, service used, PHI exposure, BAA status, BAA expiry)
4. **Production launch checklist** (all items above, ordered by dependency)
5. **Deployment runbook** with rollback steps
6. **Breach response plan** (roles, notification timeline, HHS/OCR reporting threshold)
7. **Phase exit checklist** — confirm each Done-When criterion
