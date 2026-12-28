#!/usr/bin/env python3
"""Static repository checks. These validate project artifacts, not agent behavior."""
from pathlib import Path
import re
import sys

ROOT = Path(__file__).resolve().parents[1]

def read(path: str) -> str:
    file = ROOT / path
    if not file.is_file():
        raise AssertionError(f"Missing required file: {path}")
    return file.read_text(encoding="utf-8")

def check(condition: bool, message: str) -> None:
    if not condition:
        raise AssertionError(message)

def main() -> int:
    spec = read("SPEC.md")
    architecture = read("Architecture.md")
    place = read("PLACE.md")
    practice = read("Practice.md")
    evals = read("EVALS.md")
    readme = read("README.md")

    check("Definition of Done" in spec, "SPEC must define a Definition of Done")
    check("Background" in place and "Scheduled" in place and "Real-time" in place,
          "PLACE must document all three workflow types")
    check("Dashboard" in place and "Backend" in place and "PostgreSQL" in place,
          "PLACE must locate the main application components")
    check("Secrets" in place, "PLACE must explain secrets handling")
    check("Deployment" in place or "Deployment לא נכלל" in place,
          "PLACE must state deployment scope")
    check("flowchart" in architecture, "Architecture must include its architecture diagram")
    check("אפיון בלבד" in readme, "README must not imply that the app is implemented")

    steps = re.findall(r"^## \d+\. ", practice, flags=re.MULTILINE)
    check(len(steps) == 8, f"Practice must have exactly 8 workflow steps; found {len(steps)}")

    eval_ids = re.findall(r"\| (E\d{2}) \|", evals)
    check(sorted(set(eval_ids)) == [f"E{i:02d}" for i in range(1, 11)],
          "EVALS must define E01 through E10")
    check("Planned" in evals and "not" in evals.lower(),
          "EVALS must clearly distinguish planned cases from executed tests")

    print("PASS: required project files exist")
    print("PASS: Place covers workflow types, components, secrets, and deployment scope")
    print("PASS: Practice contains exactly 8 workflow steps")
    print("PASS: EVALS defines E01–E10")
    print("PASS: README and SPEC preserve the documented project scope")
    print("NOTE: These are static documentation checks, not Unit/Integration/E2E tests or agent Evals")
    return 0

if __name__ == "__main__":
    try:
        raise SystemExit(main())
    except AssertionError as exc:
        print(f"FAIL: {exc}", file=sys.stderr)
        raise SystemExit(1)
