# Test & Eval Report — Assignment Review

## Scope
This report records checks performed on the repository documentation in branch `feature/agentic-engineering-assignment`. It does not claim that the agent was re-run or that the target application was tested.

## Documentation checks

| Check | Result |
|---|---|
| Eval E01 defined | PASS |
| Eval E02 defined | PASS |
| Eval E03 defined | PASS |
| Eval E04 defined | PASS |
| Eval E05 defined | PASS |
| Eval E06 defined | PASS |
| Eval E07 defined | PASS |
| Eval E08 defined | PASS |
| Eval E09 defined | PASS |
| Eval E10 defined | PASS |
| E02–E10 explicitly marked Planned | PASS |
| Eval document separates Planned cases from the two recorded E01 runs (001 FAIL, 002 PASS) | PASS |
| Practice requires testing and evidence | PASS |
| Prior run records one synthetic case | PASS |
| Prior run explicitly lists untested behaviors | PASS |
| POC documentation discrepancy detected | PASS |

**Result:** 16/16 documentation checks passed.

## Existing agent-run evidence
`RUN_RESULTS.md` reports one completed run on one synthetic case containing 30 documents. It reports 42 citations checked and a preliminary external evaluation. The report itself states that this was one run only and that several behaviors were not tested. These figures are recorded as reported evidence; this repository review did not independently reproduce them.

## Agent Evals
`EVALS.md` defines ten repeatable scenarios (E01–E10). E02–E10 remain **Planned**. E01 was run twice against the agent. Run 001 was recorded as **FAIL** because the output structure did not match the grader (`evals/E01/RUN_001.md`; the raw CSV was not available then). Run 002 produced an `evidence.csv` that the grader accepted: **PASS** on the deterministic check only (`evals/E01/RUN_002.md`); one run, no human review of meaning.

## Not tested in this review
- No live Managed Agent session was launched by this documentation review (E01 runs 001 and 002 were performed separately by the project owner).
- No prompt or model change was made.
- No unit/integration/E2E suite for an application exists or was run; the repository holds documentation and configuration, not an application. The only automated checks are the static documentation checks and the E01 grader self-tests (see the update below), which do not test agent behavior.
- No real client data was used.
- No deployment was attempted (out of scope for this assignment).

## Important open issue
The earlier documentation had inconsistent POC status descriptions. README, Architecture, and Place now distinguish the existing Managed Agents POC from the planned full application. E01 logs and downloaded output support the recorded runs; the exact current agent version and complete configuration remain unverified. GitHub Issue #1 remains open for full reconciliation.

## Conclusion
The documentation structure for Test & Evals is in place, and the documentation checks above passed. E01 failed on run 001 (output-schema mismatch) and passed the deterministic grader on run 002; this is a single passing run, not a reliability result. E02–E10 remain unexecuted and Planned. The next meaningful quality step is to reconcile the POC status and execute the Evals against a controlled synthetic dataset, recording raw outputs and grading evidence.

## Update — E01 schema-contract fix (branch `fix/e01-evidence-schema-contract`)
Checks run: `python tests/validate_project.py` and `python evals/E01/grade.py --self-test` (synthetic fixtures; they test the grader and its match to `OUTPUT_CONTRACT.md`, not the agent). The same two commands run in GitHub Actions on pushes and on Pull Requests to `main` and to `feature/agentic-engineering-assignment`. No agent version was changed or deployed, so E01 has not been re-run.

## Update — E01 run 002
Run on the owner's downloaded `evidence.csv`: `python evals/E01/grade.py evidence.csv` printed PASS (exit 0). The agent configuration change (contract added to the platform prompt) was reported by the owner; the agent version was not recorded and the session log does not contain the prompt. Full session logs and the CSV are not stored in Git.
