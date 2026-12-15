#!/usr/bin/env python3
"""Stage 554: cross-audit foundational knot/link invariant verifiers."""
from pathlib import Path
import subprocess
import sys

ROOT = Path(__file__).resolve().parents[1]
SCRIPTS = [
    "reidemeister_stage511.py",
    "unknot_stage512.py",
    "hopf_stage513.py",
    "hopf_group_stage514.py",
    "wirtinger_stage515.py",
    "borromean_stage455_alexander_polynomial.py",
    "borromean_stage456_alexander_invariance.py",
    "borromean_stage459_kauffman_jones.py",
    "borromean_stage460_jones_state_sum.py",
    "borromean_stage461_markov_jones.py",
    "borromean_stage462_jones_skein.py",
    "borromean_stage463_recursive_jones.py",
    "borromean_stage502_borromean_jones_audit.py",
]


def main():
    for name in SCRIPTS:
        path = ROOT / "scripts" / name
        assert path.is_file(), f"Missing verifier: {path}"
        result = subprocess.run(
            [sys.executable, str(path)],
            cwd=ROOT / "scripts",
            text=True,
            stdout=subprocess.PIPE,
            stderr=subprocess.STDOUT,
            check=False,
        )
        if result.returncode:
            print(result.stdout)
            raise SystemExit(f"FAIL: {name} (exit {result.returncode})")
        print(f"PASS: {name}")

    source = (ROOT / "scripts" / "hopf_group_stage514.py").read_text()
    assert "c0 - c1 + c2 == 0" in source
    assert "assert 2-1==1" not in source
    print("PASS: torus Euler characteristic is checked as 1-2+1=0")
    print(f"Stage 554: {len(SCRIPTS)} verifiers PASS")


if __name__ == "__main__":
    main()
