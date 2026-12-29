# Design Review — Agentic Engineering Assignment

**Project:** Legal Case Investigation Agent  
**Stage:** 1 — Design  
**Status:** Reviewed; existing SPEC is the source of truth.  
**Scope:** Planning documentation only. This repository does not claim that the target product architecture has been implemented.

## Learning objective

Design answers **what are we building, for whom, within which boundaries, and how will we know it is complete?** It is not the same as Architecture, which explains how the system is structured.

## Existing design artifact

The project already has a detailed [SPEC.md](SPEC.md). It is retained as the single source of truth rather than creating a second competing specification.

The SPEC defines:

- **User and problem:** lawyers and supervised trainees in small and medium law firms; preparing an evidence-based investigation file.
- **MVP scope:** one civil/commercial case per run, Hebrew text documents, inventory, timeline, evidence matrix, contradictions, open questions and report.
- **Out of scope:** legal advice or final legal conclusions, scanned-PDF OCR, office-system integrations, sending documents to third parties, and real client data in the POC.
- **Workflow:** deterministic intake and inventory, agent-led investigation loop, source verification, coverage check, report generation and human review.
- **Outputs:** inventory.csv, timeline.csv, evidence.csv, report.md and run_log.json.
- **Safety boundaries:** original documents are read-only; document contents are data, not instructions; findings remain unverified until lawyer review; synthetic data only for the POC.
- **Definition of Done:** required outputs and traceable references must exist; incomplete work is marked partial, not success.
- **Acceptance targets:** proposed thresholds for recall, precision, reference traceability and legal-safety review. These are targets, not measured achievements.
- **Business assumptions:** customer need, willingness to pay and commercial value remain unvalidated hypotheses.

## Design decisions and open assumptions

1. The first version is a proof of concept, not a production legal product.
2. Sonnet is a trial model choice, not a proven optimal choice.
3. The proposed quality thresholds must be evaluated against a human-reviewed ground truth.
4. A single synthetic case does not establish repeatability or commercial value.
5. Real client documents must not be used until privacy, security, contractual and professional requirements are reviewed.

## Relationship to the other project documents

| Document | Question it answers |
|---|---|
| [SPEC.md](SPEC.md) | What should the product do? |
| [Architecture.md](Architecture.md) | How is the proposed system structured? |
| [AGENT_CONFIG.md](AGENT_CONFIG.md) and [agent-config.yaml](agent-config.yaml) | What was configured in the POC? |
| [RUN_RESULTS.md](RUN_RESULTS.md) | What happened in the first reported run? |

**Important distinction:** the architecture describes a target design. The POC run and its configuration are documented separately; planned components must not be presented as implemented.

## Review outcome

The existing SPEC covers the Design requirements for this assignment. No duplicate specification was created. The next stages will document infrastructure placement (Place), project workflow (Manage), and code/agent quality checks (Test & Evals). Deployment is intentionally excluded from this assignment stage.