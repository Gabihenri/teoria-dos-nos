#!/usr/bin/env python3
"""AH.7.845: reconcile global algebraic-time and local segment-pair event ledgers."""
from pathlib import Path
import re
import subprocess
import sys

ROOT = Path(__file__).resolve().parents[1]
JOBS = (
    ("global-time", "verificadores/tn_v_008_simultaneous_event_groups.py"),
    ("pair-time", "verificadores/tn_v_008_deduplicated_event_audit.py"),
)

def run(label, relative):
    proc = subprocess.run(
        [sys.executable, str(ROOT / relative)],
        cwd=ROOT, text=True, capture_output=True, check=False,
    )
    if proc.returncode:
        raise AssertionError(f"{label} failed:\n{proc.stdout}\n{proc.stderr}")
    return proc.stdout

def integer(output, label):
    match = re.search(rf"^{re.escape(label)}:\s*(\d+)\s*$", output, re.M)
    if not match:
        raise AssertionError(f"missing {label!r} in output:\n{output}")
    return int(match.group(1))

def main():
    global_log = run(*JOBS[0])
    pair_log = run(*JOBS[1])

    global_roots = integer(global_log, "Root records")
    global_times = integer(global_log, "Distinct algebraic event-time clusters")
    global_multi = integer(global_log, "Clusters with multiple determinant records")
    global_max = integer(global_log, "Maximum records in one cluster")

    pair_roots = integer(pair_log, "Raw determinant-root records")
    pair_groups = integer(pair_log, "Deduplicated pair-time event groups")
    persistent_any = integer(
        pair_log,
        "Segment pairs with at least one identically-zero orientation polynomial",
    )
    persistent_all = integer(
        pair_log,
        "Segment pairs with all four orientation polynomials identically zero",
    )

    assert global_roots == pair_roots == 214, (global_roots, pair_roots)
    assert global_times == 108, global_times
    assert global_multi == 106, global_multi
    assert global_max == 2, global_max
    assert pair_groups == 214, pair_groups
    assert persistent_any == 0 and persistent_all == 0, (
        persistent_any, persistent_all
    )

    print("AH.7.845 global/local event-ledger reconciliation: PASS")
    print(f"Raw determinant-root records: {global_roots}")
    print(f"Distinct global algebraic times: {global_times}")
    print(f"Global times with multiple source records: {global_multi}")
    print(f"Maximum source records at one global time: {global_max}")
    print(f"Deduplicated segment-pair/time groups: {pair_groups}")
    print("Persistent-collinearity pairs: 0")
    print("Interpretation: 108 global instants and 214 local pair-time groups")
    print("are different counting levels, not contradictory totals.")
    print("This reconciles the two ledgers; it does not prove event-list")
    print("exhaustivity, classify all geometric incidences independently,")
    print("or establish a relative-boundary/ambient isotopy.")

if __name__ == "__main__":
    main()
