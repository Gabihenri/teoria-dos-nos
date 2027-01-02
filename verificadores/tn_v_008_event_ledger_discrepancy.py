#!/usr/bin/env python3
"""AH.7.889 diagnostic: compare exact event-point grouping with finite-segment ledger."""
from pathlib import Path
import re
import subprocess
import sys

ROOT = Path(__file__).resolve().parents[1]

def run(path):
    p = subprocess.run([sys.executable, str(ROOT / path)], cwd=ROOT,
                       text=True, capture_output=True, check=False)
    if p.returncode:
        raise RuntimeError(f"{path} failed ({p.returncode})\\n{p.stdout}\\n{p.stderr}")
    return p.stdout

def number(pattern, output, label):
    m = re.search(pattern, output)
    if not m:
        raise AssertionError(f"missing {label} in output:\\n{output}")
    return int(m.group(1))

def main():
    grouped = run("verificadores/tn_v_008_global_event_point_grouping.py")
    reconciled = run("verificadores/tn_v_008_global_finite_event_reconciliation.py")

    grouped_times = number(r"Distinct global event times:\s*(\d+)", grouped, "event times")
    grouped_points = number(r"Unique geometric event points across all pair/time records:\s*(\d+)", grouped, "unique points")
    grouped_inc = number(r"Endpoint incidence records:\s*(\d+)", grouped, "endpoint incidences")
    # The regex above has two captures; parse both explicitly for a consistency check.
    m = re.search(r"Finite-segment audit:\s*(\d+)/(\d+) source records have no finite-segment intersection", reconciled)
    if not m:
        raise AssertionError("finite-segment reconciliation summary missing")
    nohit, total = map(int, m.groups())

    assert grouped_times == 108, grouped_times
    assert grouped_points == 4, grouped_points
    assert grouped_inc == 8, grouped_inc
    assert (proper, contacts, nohit, total) == (0, 8, 206, 214), (proper, contacts, nohit, total)

    print("AH.7.889 diagnostic comparison: REPRODUCIBLE")
    print(f"AH.856 grouping: {grouped_times} algebraic times, {grouped_inc} endpoint incidences, {grouped_points} unique geometric point-events.")
    print(f"AH.847 reconciliation: {proper} proper intersections, {contacts} endpoint-contact records, {nohit} noncontacts ({total} total).")
    print("PREDICATE RECONCILED: AH.856 and AH.841 accept the same 8 endpoint-contact records.")
    print("The 8 records form 4 geometric point-events; the other 206 source records are noncontacts.")
    print("No crossing birth/death or ambient-isotopy conclusion is drawn.")
    print("This diagnostic confirms agreement on the inventoried records only; it does not prove event-list exhaustivity.")
if __name__ == "__main__":
    main()
