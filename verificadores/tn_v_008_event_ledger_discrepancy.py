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

    grouped_times = number(r"Distinct global event times:\\s*(\\d+)", grouped, "event times")
    grouped_points = number(r"Unique geometric event points across all pair/time records:\\s*(\\d+)", grouped, "unique points")
    grouped_inc = number(r"Endpoint incidence records:\\s*(\\d+)", grouped, "endpoint incidences")
    finite_none = number(r"Finite-segment audit:\\s*(\\d+)/(\\d+) source records have no finite-segment intersection", reconciled, "finite no-intersection count")
    # The regex above has two captures; parse both explicitly for a consistency check.
    m = re.search(r"Finite-segment audit:\\s*(\\d+)/(\\d+) source records have no finite-segment intersection", reconciled)
    if not m:
        raise AssertionError("finite-segment reconciliation summary missing")
    nohit, total = map(int, m.groups())

    assert grouped_times == 108, grouped_times
    assert grouped_points == 5, grouped_points
    assert grouped_inc == 10, grouped_inc
    assert nohit == total == 214, (nohit, total)

    print("AH.7.889 diagnostic comparison: REPRODUCIBLE")
    print(f"AH.856 grouping: {grouped_times} algebraic times, {grouped_inc} endpoint incidences, {grouped_points} unique geometric point-events.")
    print(f"AH.847 reconciliation: {nohit}/{total} determinant-root records classified as having no finite-segment intersection.")
    print("DISCREPANCY CONFIRMED: the two pipelines do not currently reconcile.")
    print("No event classification is promoted and no crossing birth/death conclusion is drawn.")
    print("Required next work: trace the five AH.856 point-events to their exact source determinant records,")
    print("compare parameter intervals and segment indices, and identify the differing finite-segment predicate.")
    print("This diagnostic confirms reproducibility only; it is not a mathematical resolution.")
if __name__ == "__main__":
    main()
