#!/usr/bin/env python3
"""AH.7.560-C15: verify the integral coordinate transport and its inverse."""
import importlib.util
from pathlib import Path
import sympy as sp
spec=importlib.util.spec_from_file_location("transport",Path("verificadores/ah7553_c15_transport_central_parameters_m2_m3.py"))
tr=importlib.util.module_from_spec(spec);spec.loader.exec_module(tr)
base=tr.base
def main():
 P=tr.P;Q=tr.Pinv
 assert P.det() in (1,-1)
 assert P*Q==sp.eye(4) and Q*P==sp.eye(4)
 H2=sp.Matrix(base.MODELS["M2"]["H"]);H3=sp.Matrix(base.MODELS["M3"]["H"])
 a2=sp.Matrix(base.MODELS["M2"]["a"]);a3=sp.Matrix(base.MODELS["M3"]["a"])
 assert P*H2==H3*P and P*a2==a3
 # Check both directions on the full integer lattice generators.
 for j in range(4):
  e=sp.eye(4)[:,j]
  assert P*(Q*e)==e
  assert Q*(P*e)==e
 # Corrected kernel basis is P times M2 kernel basis.
 spec2=importlib.util.spec_from_file_location("a544",Path("verificadores/ah7544_c15_stabilizer_subgroups.py"))
 a=importlib.util.module_from_spec(spec2);spec2.loader.exec_module(a)
 B2=sp.Matrix.hstack(*[sp.Matrix(v) for v in a.KERNELS["M2"]])
 B3=sp.Matrix.hstack(*[sp.Matrix(v) for v in a.KERNELS["M3"]])
 assert P*B2==B3
 assert (sp.eye(4)+H3)*B3==sp.zeros(4,2)
 print("det(P) =",P.det())
 print("P and P^{-1} are exact integral inverses: PASS")
 print("Intertwining of H and transport of a in both directions: PASS")
 print("Corrected kernel basis B3=P B2: PASS")
 print("Scope: integral lattice equivalence and kernel transport; no central extension classification.")
if __name__=="__main__":main()
