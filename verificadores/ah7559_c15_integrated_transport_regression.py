#!/usr/bin/env python3
"""AH.7.559-C15: integrated regression audit of the corrected M2-M3 transport chain."""
import subprocess,sys
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]
SCRIPTS=[
 "verificadores/ah7553_c15_transport_central_parameters_m2_m3.py",
 "verificadores/ah7554_c15_section_change_naturality.py",
 "verificadores/ah7555_c15_lift_change_covariance.py",
 "verificadores/ah7556_c15_integral_kernel_correction.py",
 "verificadores/ah7557_c15_recompute_stabilizers_saturated_kernel.py",
 "verificadores/ah7558_c15_stabilizer_transport_m2_m3.py",
]
def main():
 for rel in SCRIPTS:
  path=ROOT/rel
  if not path.exists():
   # AH.556 has its own stage-specific verifier under the established AH.542 filename.
   if "7556" in rel: path=ROOT/"verificadores/ah7542_c15_integral_kernel_I_plus_H.py"
   else: raise FileNotFoundError(path)
  print("\n=== RUN",path.name,"===",flush=True)
  subprocess.run([sys.executable,str(path)],cwd=ROOT,check=True)
 print("\nPASS: all current transport, section, lift, kernel and stabilizer regressions passed.")
 print("Scope: finite class-two presentation ansatz and the explicitly tested algebraic identities.")
if __name__=="__main__":main()
