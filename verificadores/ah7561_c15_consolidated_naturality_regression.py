#!/usr/bin/env python3
"""AH.7.561-C15: consolidated naturality regression after corrected M2-M3 transport."""
import runpy
from pathlib import Path
ROOT=Path("verificadores")
STEPS=[
 "ah7553_c15_transport_central_parameters_m2_m3.py",
 "ah7554_c15_section_change_naturality.py",
 "ah7555_c15_lift_change_covariance.py",
 "ah7560_c15_bidirectional_integral_transport.py",
]
def main():
 for name in STEPS:
  path=ROOT/name
  assert path.is_file(),f"missing verifier: {path}"
  print(f"\n=== {name} ===",flush=True)
  runpy.run_path(str(path),run_name="__main__")
 print("\nAH.561 consolidated naturality regression: PASS")
 print("Scope: finite class-two presentation ansatz and stated finite regression sets; not a completeness theorem.")
if __name__=="__main__":main()
