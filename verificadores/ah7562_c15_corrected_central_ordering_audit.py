#!/usr/bin/env python3
"""AH.7.562-C15: audit and regression-test the corrected central ordering term."""
import runpy
from pathlib import Path
ROOT=Path("verificadores")
for name in (
 "ah7553_c15_transport_central_parameters_m2_m3.py",
 "ah7554_c15_section_change_naturality.py",
 "ah7555_c15_lift_change_covariance.py",
 "ah7560_c15_bidirectional_integral_transport.py",
):
 path=ROOT/name
 assert path.is_file(),f"missing verifier: {path}"
 print(f"\n=== {name} ===",flush=True)
 runpy.run_path(str(path),run_name="__main__")
print("\nAH.562 corrected central-ordering audit: PASS")
print("Scope: finite class-two presentation ansatz and explicit regression sets only.")
