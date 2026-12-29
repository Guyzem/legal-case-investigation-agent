# Output contract — next POC version (planned)

**Status: configured (reported by the project owner) and executed once.** The owner added the contract to the platform prompt; the agent version number was not recorded or verified. Run 002 was graded against it and passed the deterministic E01 grader (`evals/E01/RUN_002.md`). One run only.

This file defines an explicit output contract for the *next* POC agent version. It does not replace or edit:
- `SPEC.md` §5 (unchanged; it remains the product-level specification).
- `agent-config.yaml` and `AGENT_CONFIG.md` (kept as the historical record of the configuration that produced the first POC run and E01 run 001).

The contract is a documented deviation from `SPEC.md` §5, which defines a claim-level `evidence.csv` without a quote column. It exists because Eval E01 needs a per-quote row (document, exact quote, role) that can be checked deterministically.

## Why it is needed
The current system prompt names the output files but not their columns. In E01 run 001 the agent chose its own headers (`source_doc`, `type`, ...) and the grader, written for different headers, failed. See `evals/E01/RUN_001.md`.

## `evidence.csv` (UTF-8, header row required, one row per quote)

| Column | Required | Rule |
|---|---|---|
| `finding_id` | yes | `F-001`, `F-002`, ... |
| `finding_title` | yes | Short description; a claim by a document is not a proven fact |
| `doc_id` | yes | Document ID from the inventory (e.g. `D01`); must exist in `inventory.csv` |
| `exact_quote` | yes | Verbatim text copied from the source document, not a paraphrase |
| `role_of_quote` | yes | Exactly one of `supporting`, `contradicting`, `context` |
| `contradicting_evidence` | yes | Document IDs and quotes of opposing evidence, or `none found` |
| `uncertainty` | yes | Open points; do not guess missing facts |
| `review_status` | yes | `pending human review` unless a lawyer approved |

Rules: column names and order are exact; `role_of_quote` takes only the listed English values; extra columns are not allowed in this version.

## Not defined here
Unique `finding_id` per row is not required (run 002 repeated IDs, one row per quote).
`inventory.csv`, `timeline.csv`, `report.md` and `run_log.json` keep the shapes described in `AGENT_CONFIG.md` §9 for now. Aligning them is a separate task.

## Prompt addition (proposed text; the exact text applied on the platform is not stored in this repository)
> `evidence.csv` must have exactly these columns, in this order: finding_id, finding_title, doc_id, exact_quote, role_of_quote, contradicting_evidence, uncertainty, review_status. `role_of_quote` must be one of: supporting, contradicting, context. `exact_quote` must be copied verbatim from the source document.

Any further prompt change must be recorded with its agent version and followed by a new E01 run.
