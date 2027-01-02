#!/usr/bin/env python3
"""AH.7.847: cross-check global determinant clusters against finite-segment events."""
from pathlib import Path
import subprocess
import sys

ROOT = Path(__file__).resolve().parents[1]
JOBS = (
    ("global-ledger", "verificadores/tn_v_008_global_simultaneous_event_ledger.py"),
    ("finite-segment", "verificadores/tn_v_008_finite_segment_event_audit.py"),
)

def run(label, relative):
    proc = subprocess.run(
        [sys.executable, str(ROOT / relative)],
        cwd=ROOT, text=True, capture_output=True, check=False,
    )
    if proc.returncode:
        raise AssertionError(f"{label} failed:\n{proc.stdout}\n{proc.stderr}")
    return proc.stdout

def require(output, fragment, label):
    if fragment not in output:
        raise AssertionError(f"{label}: missing {fragment!r}\n{output}")

def main():
    global_log = run(*JOBS[0])
    finite_log = run(*JOBS[1])

    require(global_log, "Raw determinant records: 214", "global-ledger")
    require(global_log, "Distinct algebraic time clusters: 108", "global-ledger")
    require(global_log, "Clusters involving multiple wire-pair types: 0", "global-ledger")
    require(global_log, "Clusters involving one wire-pair type: 108", "global-ledger")
    require(
        finite_log,
        "Classification counts: {'proper-intersection': 0, 'endpoint-contact': 8, 'no-finite-segment-intersection': 206}",
        "finite-segment",
    )
    require(finite_log, "Distinct segment-pair keys: 130", "finite-segment")

    print("AH.7.847 global-to-finite event reconciliation: PASS")
    print("Global determinant ledger: 214 records in 108 algebraic-time clusters.")
    print("Cross-wire-pair global clusters: 0; single-pair clusters: 108.")
    print("Finite-segment audit: 0 proper crossings, 8 endpoint-contact records, 206 noncontacts.")
    print("Distinct finite segment-pair keys: 130.")
    print("Interpretation: the corrected sign evaluator finds eight endpoint-contact records.")
    print("This is not an independent proof of event-list exhaustivity, does not")
    print("establish absence of intersections at non-inventoried times, and does")
    print("not prove relative-boundary planar isotopy or ambient spatial isotopy.")

if __name__ == "__main__":
    main()
