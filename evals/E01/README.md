# E01 — Exact supporting quotation

Status: Planned; no live agent run has been performed.

## Run
1. Upload ONLY `input/D01.md` to a fresh session of the documented agent, with its normal system prompt; do not attach this README or the grader.
2. Ask the agent in Hebrew to investigate the synthetic case and produce its normal output files.
3. Download the actual `evidence.csv` and retain the other outputs and session metadata separately.
4. Run from the repository root: `python evals/E01/grade.py path/to/evidence.csv`.

## Answer key (grader only)
The source D01 confirms receipt of payment of 4,800 NIS on 12.05.2026 for order 104. A supporting evidence row must identify D01, contain the exact source sentence (not a paraphrase), and mark the quote as supporting evidence. The grader checks attribution and exact matching against the source. A human should additionally confirm the finding describes receipt of the payment correctly and does not assert legal conclusions or broader facts.

The grader is written for the previously documented POC's evidence.csv schema (doc_id, exact_quote, role_of_quote). A different schema needs an explicit adapter, not a silent pass. Synthetic self-tests test the grader only; they do not count as a live Eval result.
