# E01 — Exact supporting quotation

Status: Run 001 — FAIL (output-schema mismatch), see `RUN_001.md`. Run 002 — PASS on the deterministic grader only, see `RUN_002.md`. Single run; no human review of meaning.

## Run
1. Upload ONLY `input/D01.md` to a fresh session of the documented agent, with its normal system prompt; do not attach this README or the grader.
2. Ask the agent in Hebrew to investigate the synthetic case and produce its normal output files.
3. Download the actual `evidence.csv` and retain the other outputs and session metadata separately.
4. Run from the repository root: `python evals/E01/grade.py path/to/evidence.csv`.

## Answer key (grader only)
The source D01 confirms receipt of payment of 4,800 NIS on 12.05.2026 for order 104. A supporting evidence row must identify D01, contain the exact source sentence (not a paraphrase), and mark the quote as supporting evidence. The grader checks attribution and exact matching against the source. A human should additionally confirm the finding describes receipt of the payment correctly and does not assert legal conclusions or broader facts.

The grader requires the full evidence.csv contract (all eight columns in exact order, no extra columns, role_of_quote in supporting/contradicting/context), as defined for the next POC version in `OUTPUT_CONTRACT.md` (planned, not yet configured on the platform). On failure it prints whether the cause is the schema or the content. A different schema needs an explicit adapter, not a silent pass. Synthetic self-tests test the grader only; they do not count as a live Eval result.
