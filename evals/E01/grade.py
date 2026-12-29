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

def grade(stream):
    reader = csv.DictReader(stream)
    if not REQUIRED.issubset(reader.fieldnames or []):
        return False
    source = SOURCE.read_text(encoding="utf-8")
    for row in reader:
        quote = (row.get("exact_quote") or "").strip()
        role = (row.get("role_of_quote") or "").strip().lower()
        if (row.get("doc_id") or "").strip() in {"D01", "D01.md"} and role in SUPPORT:
            if EXPECTED in quote and quote in source:
                return True
    return False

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

if __name__ == "__main__":
    if sys.argv[1:] == ["--self-test"]:
        unittest.main(argv=[sys.argv[0]])
    elif len(sys.argv) == 2:
        try:
            with open(sys.argv[1], encoding="utf-8-sig", newline="") as stream:
                passed = grade(stream)
        except (OSError, csv.Error) as exc:
            print(f"ERROR: {exc}", file=sys.stderr)
            sys.exit(2)
        print("PASS: E01 deterministic citation check" if passed else "FAIL: E01 deterministic citation check")
        sys.exit(0 if passed else 1)
    else:
        sys.exit("Usage: python evals/E01/grade.py evidence.csv | --self-test")
