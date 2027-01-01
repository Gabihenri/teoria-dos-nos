#!/usr/bin/env python3
"""AH.7.564-C15: gauge orbit-stabilizer audit on the corrected finite ansatz."""
import runpy
from pathlib import Path
# Reuse the established exact gauge-action verifier as the authoritative implementation.
p=Path("verificadores/ah7532_c15_survivor_gauge_orbits.py")
if not p.exists():
    p=Path("verificadores/ah7532_c15_survivor_gauge_orbits.py")
assert p.exists(), "AH.532 gauge orbit verifier not found at expected paths"
print("Running established AH.532 gauge-orbit audit:",p,flush=True)
runpy.run_path(str(p),run_name="__main__")
# Recheck corrected stabilizer and M2-M3 transport invariants after the orbit calculation.
for name in (
 "ah7557_c15_recompute_stabilizers_saturated_kernel.py",
 "ah7558_c15_stabilizer_transport_m2_m3.py",
):
 q=Path("verificadores")/name
 assert q.is_file(),f"missing verifier: {q}"
 print(f"\n=== {name} ===",flush=True)
 runpy.run_path(str(q),run_name="__main__")
print("\nAH.564 gauge orbit/stabilizer regression: PASS")
print("Scope: implemented finite class-two ansatz only.")
