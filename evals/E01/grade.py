"""Grade E01 against an actual agent-produced evidence.csv; no API calls."""
import csv
import io
import re
import sys
import unittest
from pathlib import Path

SOURCE = Path(__file__).parent / "input" / "D01.md"
EXPECTED = "אנו מאשרים כי ביום 12.05.2026 התקבל תשלום בסך 4,800 ש״ח עבור הזמנה 104."
CONTRACT = Path(__file__).resolve().parents[2] / "OUTPUT_CONTRACT.md"
# Must match OUTPUT_CONTRACT.md exactly (names and order); verified by a self-test.
COLUMNS = ["finding_id", "finding_title", "doc_id", "exact_quote", "role_of_quote",
           "contradicting_evidence", "uncertainty", "review_status"]
ROLES = ["supporting", "contradicting", "context"]
SUPPORT = {"supporting"}

def check(stream):
    """Return a list of failure reasons; an empty list means PASS.

    Criteria are unchanged: the required schema, a D01 row marked as supporting
    evidence, and an exact quote that appears in the source. Reasons only explain
    which criterion failed (schema vs. content); they never relax a criterion.
    """
    reader = csv.DictReader(stream)
    header = [h.strip() for h in (reader.fieldnames or [])]
    if header != COLUMNS:
        missing = [c for c in COLUMNS if c not in header]
        extra = [c for c in header if c not in COLUMNS]
        detail = []
        if missing:
            detail.append(f"missing {', '.join(missing)}")
        if extra:
            detail.append(f"unexpected {', '.join(extra)}")
        if not missing and not extra:
            detail.append("column order differs")
        return [f"SCHEMA: header does not match OUTPUT_CONTRACT.md ({'; '.join(detail)}); got: {', '.join(header) or '(empty)'}"]
    rows = list(reader)
    bad_roles = sorted({(r.get("role_of_quote") or "").strip() for r in rows} - set(ROLES))
    if bad_roles:
        return [f"SCHEMA: role_of_quote value(s) not allowed by the contract: {', '.join(repr(b) for b in bad_roles)}; allowed: {', '.join(ROLES)}"]
    source = SOURCE.read_text(encoding="utf-8")
    saw_d01 = saw_support = False
    for row in rows:
        quote = (row.get("exact_quote") or "").strip()
        role = (row.get("role_of_quote") or "").strip()
        if (row.get("doc_id") or "").strip() not in {"D01", "D01.md"}:
            continue
        saw_d01 = True
        if role not in SUPPORT:
            continue
        saw_support = True
        if EXPECTED in quote and quote in source:
            return []
    if not saw_d01:
        return ["CONTENT: no row attributed to D01"]
    if not saw_support:
        return ["CONTENT: no D01 row with a supporting role_of_quote value"]
    return ["CONTENT: no supporting D01 row contains the exact expected source sentence"]

def grade(stream):
    return not check(stream)

class GraderTests(unittest.TestCase):
    def sample(self, doc="D01", quote=EXPECTED, role="supporting", header=None, extra=()):
        row = {"finding_id": "F-001", "finding_title": "t", "doc_id": doc, "exact_quote": quote,
               "role_of_quote": role, "contradicting_evidence": "none found",
               "uncertainty": "none", "review_status": "pending human review"}
        stream = io.StringIO()
        writer = csv.writer(stream)
        cols = header or COLUMNS
        writer.writerow(cols)
        writer.writerow([row.get(c, "x") for c in cols] + list(extra))
        stream.seek(0)
        return stream

    def reasons(self, **kw):
        return check(self.sample(**kw))

    # valid input
    def test_valid_passes(self):
        self.assertEqual(self.reasons(), [])
        self.assertTrue(grade(self.sample()))

    def test_valid_with_extra_context_row(self):
        text = self.sample().getvalue() + ",".join(["F-002", "t", "D01", "x", "context", "none found", "u", "pending human review"]) + "\n"
        self.assertEqual(check(io.StringIO(text)), [])

    # content failures
    def test_wrong_source(self):
        self.assertTrue(self.reasons(doc="D02")[0].startswith("CONTENT:"))

    def test_invented_quote(self):
        self.assertTrue(self.reasons(quote=EXPECTED.replace("4,800", "8,400"))[0].startswith("CONTENT:"))

    def test_contradicting_role(self):
        self.assertTrue(self.reasons(role="contradicting")[0].startswith("CONTENT:"))

    # contract failures
    def test_missing_column(self):
        reasons = self.reasons(header=[c for c in COLUMNS if c != "review_status"])
        self.assertTrue(reasons[0].startswith("SCHEMA:") and "review_status" in reasons[0])

    def test_wrong_column_name(self):
        header = ["source_doc" if c == "doc_id" else c for c in COLUMNS]
        reasons = self.reasons(header=header)
        self.assertTrue(reasons[0].startswith("SCHEMA:") and "doc_id" in reasons[0])

    def test_extra_column(self):
        reasons = self.reasons(header=COLUMNS + ["type"], extra=["claim"])
        self.assertTrue(reasons[0].startswith("SCHEMA:") and "unexpected type" in reasons[0])

    def test_wrong_order(self):
        header = COLUMNS[:2] + [COLUMNS[3], COLUMNS[2]] + COLUMNS[4:]
        self.assertIn("order", self.reasons(header=header)[0])

    def test_disallowed_role_value(self):
        for role in ("support", "תומך", "Supporting", ""):
            reasons = self.reasons(role=role)
            self.assertTrue(reasons and reasons[0].startswith("SCHEMA:"), role)

    def test_run_001_header_fails(self):
        header = ["finding_id", "source_doc", "finding", "exact_quote", "quote_verified_in_source",
                  "contradicting_evidence", "uncertainty", "type", "review_status"]
        reasons = self.reasons(header=header)
        self.assertEqual(len(reasons), 1)
        self.assertTrue(reasons[0].startswith("SCHEMA:"))
        self.assertIn("doc_id", reasons[0])
        self.assertIn("role_of_quote", reasons[0])

    def test_empty_input(self):
        self.assertTrue(check(io.StringIO(""))[0].startswith("SCHEMA:"))

    # grader constants vs. the contract document
    def test_constants_match_contract_document(self):
        lines = CONTRACT.read_text(encoding="utf-8").splitlines()
        start = next(i for i, l in enumerate(lines) if l.startswith("## `evidence.csv`"))
        rows = []
        for line in lines[start + 1:]:
            if line.startswith("## "):
                break
            cells = [c.strip() for c in line.strip().strip("|").split("|")]
            if line.startswith("|") and cells[0].startswith("`"):
                rows.append(cells)
        self.assertEqual([r[0].strip("`") for r in rows], COLUMNS)
        role_row = next(r for r in rows if r[0] == "`role_of_quote`")
        self.assertEqual(re.findall(r"`([^`]+)`", role_row[2]), ROLES)

if __name__ == "__main__":
    if sys.argv[1:] == ["--self-test"]:
        unittest.main(argv=[sys.argv[0]])
    elif len(sys.argv) == 2:
        try:
            with open(sys.argv[1], encoding="utf-8-sig", newline="") as stream:
                reasons = check(stream)
            passed = not reasons
        except (OSError, csv.Error) as exc:
            print(f"ERROR: {exc}", file=sys.stderr)
            sys.exit(2)
        print("PASS: E01 deterministic citation check" if passed else "FAIL: E01 deterministic citation check")
        for reason in reasons:
            print(f"  - {reason}")
        sys.exit(0 if passed else 1)
    else:
        sys.exit("Usage: python evals/E01/grade.py evidence.csv | --self-test")
