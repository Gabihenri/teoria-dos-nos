#!/usr/bin/env python3
"""AH.7.844: reproducible synthesis audit of the TN-V-008 candidate.

Re-runs the exact finite-event, rational-cell and persistent-collinearity
verifiers and checks their reported invariants agree. This is a meta-audit
of those computations, not an independent proof of ambient isotopy.
"""
from pathlib import Path
import subprocess
import sys

ROOT = Path(__file__).resolve().parents[1]
SCRIPTS = (
    ("finite-event", "verificadores/tn_v_008_finite_segment_event_audit.py"),
    ("event-cells", "verificadores/tn_v_008_event_cell_classification.py"),
    ("persistent-collinearity", "verificadores/tn_v_008_persistent_collinearity_projection.py"),
)

def run(label, relative):
    proc = subprocess.run(
        [sys.executable, str(ROOT / relative)],
        cwd=ROOT, text=True, capture_output=True, check=False,
    )
    if proc.returncode:
        raise AssertionError(
            f"{label} failed ({proc.returncode})\n{proc.stdout}\n{proc.stderr}"
        )
    return proc.stdout

def require(output, fragment, label):
    if fragment not in output:
        raise AssertionError(f"{label}: missing expected output {fragment!r}\n{output}")

def main():
    outputs = {label: run(label, path) for label, path in SCRIPTS}
    finite = outputs["finite-event"]
    cells = outputs["event-cells"]
    persistent = outputs["persistent-collinearity"]

    require(finite, "Root records: 214", "finite-event")
    require(finite, "no-finite-segment-intersection", "finite-event")
    require(cells, "Complementary rational sample cells: 217", "event-cells")
    require(cells, "Cells preserving one proper crossing per pair: 217", "event-cells")
    require(cells, "Cells failing the crossing-count test: []", "event-cells")
    require(persistent, "Persistently collinear segment pairs: 0", "persistent-collinearity")
    require(persistent, "Pairs with projected interval analysis: 0", "persistent-collinearity")

    print("AH.7.844 TN-V-008 event-synthesis audit: PASS")
    print("Finite-event records: 214; no finite-segment intersection reported.")
    print("Rational sample cells: 217; all preserve one proper crossing per pair.")
    print("Persistently collinear pairs: 0; projection contingency is empty.")
    print("Interpretation: the three component verifiers are mutually consistent.")
    print("This synthesis does not replace a proof that the event list is exhaustive,")
    print("does not certify the algebraic instants by a new method, and does not")
    print("establish a relative-boundary planar isotopy or ambient spatial isotopy.")
    print("The height order A>B>C is a separate spatial-lift obligation.")

if __name__ == "__main__":
    main()
