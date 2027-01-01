#!/usr/bin/env python3
"""AH.7.563-C15: recompute realized stabilizer patterns with corrected saturated kernels."""
import runpy
from pathlib import Path
ROOT=Path("verificadores")
for name in (
 "ah7547_c15_realized_stabilizer_subgroups.py",
 "ah7548_c15_integrated_kernel_stabilizer_audit.py",
 "ah7557_c15_recompute_stabilizers_saturated_kernel.py",
 "ah7558_c15_stabilizer_transport_m2_m3.py",
 "ah7562_c15_corrected_central_ordering_audit.py",
):
 path=ROOT/name
 assert path.is_file(),f"missing verifier: {path}"
 print(f"\n=== {name} ===",flush=True)
 runpy.run_path(str(path),run_name="__main__")
print("\nAH.563 corrected-kernel stabilizer recomputation: PASS")
print("Counts and patterns are restricted to the finite relation-valid class-two ansatz.")
