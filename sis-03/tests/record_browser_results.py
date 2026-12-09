"""Update the report and declaration from a completed run_browser.sh capture."""
import json
from pathlib import Path
import re
import subprocess
import sys

root = Path(__file__).resolve().parents[1]
evidence = root / "evidence"
rows = json.loads((evidence / "browser-cases.json").read_text())
if [r["case"] for r in rows] != [f"T{i}" for i in range(1, 13)]:
    raise ValueError("Expected twelve ordered case observations")
for filename in ("before-1.png", "after-1.png", "final-narrow.png"):
    if not (evidence / filename).read_bytes().startswith(b"\x89PNG\r\n\x1a\n"):
        raise ValueError(f"Missing PNG capture: {filename}")
p = root / "report.md"
report = p.read_text()
for row in rows:
    values = [row["original"], row["final"]]
    if any(value not in {"Available", "Unavailable", "Not testable"} for value in values):
        raise ValueError(f"Unexpected decision in {row['case']}")
    pattern = rf"^\| {row['case']} \|.*$"
    def replace(match):
        cells = match[0].strip("|").split("|")
        return "| " + " | ".join([cell.strip() for cell in cells[:6]] + values) + " |"
    report, changed = re.subn(pattern, replace, report, flags=re.M)
    if changed != 1:
        raise ValueError(f"Unexpected number of table rows for {row['case']}")
report = re.sub(r"^The page columns are unverified browser cases\..*$",
                "Both pages were run in Chrome. T12 used a 375 × 812 viewport. The original rooms contain extra sample bookings. T4 and T5 used Engineering Hall. The original page cannot enter T8 or T9 and has no matching T10 fixture. T11 records the second click.", report, flags=re.M)
report = report.replace("The browser capture is pending.", "Chrome captured both end fields.")
report = re.sub(r"^\| E2, E3, C4 \|.*\n", "", report, flags=re.M)
report = re.sub(r"^\| C4 \|.*\n", "", report, flags=re.M)
expected = re.findall(r"^\| T\d+ \|[^|]+\|[^|]+\| ([^|]+?) \|", report, re.M)
mismatches = [r["case"] for r,e in zip(rows,expected) if r["final"] != e]
if mismatches:
    report += "| C4 | The final browser result differs for " + ", ".join(mismatches) + ". | Inspect the saved observations and repeat these cases. |\n"
p.write_text(report)
run = subprocess.run([sys.executable, "tests/check_sis.py", "--json"], cwd=root, capture_output=True, text=True)
check = json.loads(run.stdout)
declaration = root / "submission.yml"
s = declaration.read_text()
for key in ("pass", "fail", "error"):
    s = re.sub(rf"^  {key}: .*", f"  {key}: {check['counts'][key.upper()]}", s, flags=re.M)
sha = subprocess.check_output(["git", "rev-parse", "--short", "HEAD"], cwd=root, text=True).strip()
s = re.sub(r"^  commit: .*", f"  commit: {sha}", s, flags=re.M)
s = re.sub(r"^  page_final_matches: .*", f"  page_final_matches: {check['measured']['page_final_matches']}", s, flags=re.M)
bad = [r["id"] for r in check["rows"] if r["verdict"] != "PASS"]
s = re.sub(r"^known_fails: .*", "known_fails: [" + ", ".join(bad) + "]", s, flags=re.M)
s = re.sub(r"^  results_observed: .*", "  results_observed: yes", s, flags=re.M)
declaration.write_text(s)
print(check["counts"], "Known fails:", bad)
subprocess.run([sys.executable, "tests/validate_submission.py"], cwd=root, check=True)
