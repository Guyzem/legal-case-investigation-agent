"""Grade E01 against an actual agent-produced evidence.csv; no API calls."""
import csv
import io
import sys
import unittest
from pathlib import Path

SOURCE = Path(__file__).parent / "input" / "D01.md"
EXPECTED = "אנו מאשרים כי ביום 12.05.2026 התקבל תשלום בסך 4,800 ש״ח עבור הזמנה 104."
REQUIRED = {"doc_id", "exact_quote", "role_of_quote"}
SUPPORT = {"support", "supporting", "supports", "supporting evidence", "תומך", "תומכת", "ראיה תומכת"}

def check(stream):
    """Return a list of failure reasons; an empty list means PASS.

    Criteria are unchanged: the required schema, a D01 row marked as supporting
    evidence, and an exact quote that appears in the source. Reasons only explain
    which criterion failed (schema vs. content); they never relax a criterion.
    """
    reader = csv.DictReader(stream)
    header = [h.strip() for h in (reader.fieldnames or [])]
    missing = sorted(REQUIRED - set(header))
    if missing:
        return [f"SCHEMA: missing required column(s) {', '.join(missing)}; got header: {', '.join(header) or '(empty)'}"]
    source = SOURCE.read_text(encoding="utf-8")
    saw_d01 = saw_support = False
    for row in reader:
        quote = (row.get("exact_quote") or "").strip()
        role = (row.get("role_of_quote") or "").strip().lower()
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
    def sample(self, doc, quote, role="supporting"):
        stream = io.StringIO()
        writer = csv.writer(stream)
        writer.writerow(["doc_id", "exact_quote", "role_of_quote"])
        writer.writerow([doc, quote, role])
        stream.seek(0)
        return stream

    def test_correct(self):
        self.assertTrue(grade(self.sample("D01", EXPECTED)))

    def test_wrong_source(self):
        self.assertFalse(grade(self.sample("D02", EXPECTED)))

    def test_invented_quote(self):
        self.assertFalse(grade(self.sample("D01", EXPECTED.replace("4,800", "8,400"))))

    def test_wrong_role(self):
        self.assertFalse(grade(self.sample("D01", EXPECTED, "contradicting")))

    def test_missing_fields(self):
        self.assertFalse(grade(io.StringIO("doc_id,quote\nD01,anything\n")))

    def test_run_001_header_fails_with_schema_reason(self):
        # Header observed in the first live run (see RUN_001.md); values are synthetic.
        header = "finding_id,source_doc,finding,exact_quote,quote_verified_in_source,contradicting_evidence,uncertainty,type,review_status\n"
        row = f"F-001,D01,x,{EXPECTED},True,none,none,claim,pending human review\n"
        reasons = check(io.StringIO(header + row))
        self.assertEqual(len(reasons), 1)
        self.assertTrue(reasons[0].startswith("SCHEMA:"))
        self.assertIn("doc_id", reasons[0])
        self.assertIn("role_of_quote", reasons[0])

    def test_content_failures_are_labelled(self):
        self.assertTrue(check(self.sample("D02", EXPECTED))[0].startswith("CONTENT:"))
        self.assertTrue(check(self.sample("D01", EXPECTED, "contradicting"))[0].startswith("CONTENT:"))
        self.assertEqual(check(self.sample("D01", EXPECTED)), [])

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
