#!/usr/bin/env python3
"""AH.7.552-C15: explicit unimodular equivalence between (H2,a2) and (H3,a3)."""
import importlib.util
from pathlib import Path
import sympy as sp
spec=importlib.util.spec_from_file_location("base","verificadores/ah7529_c15_class2_central_lift_constraints.py")
base=importlib.util.module_from_spec(spec);spec.loader.exec_module(base)
P=sp.Matrix([[1,0,0,1],[-3,1,-2,0],[-3,0,-1,-2],[0,0,0,1]])
def main():
    H2=sp.Matrix(base.MODELS["M2"]["H"]);H3=sp.Matrix(base.MODELS["M3"]["H"])
    a2=sp.Matrix(base.MODELS["M2"]["a"]);a3=sp.Matrix(base.MODELS["M3"]["a"])
    assert P.det()==-1
    assert P*H2==H3*P
    assert P*a2==a3
    assert P.inv()*H3*P==H2
    print("P =");print(P)
    print("det(P) =",P.det())
    print("P H_M2 = H_M3 P: PASS")
    print("P a_M2 = a_M3: PASS")
    print("Therefore (H_M2,a_M2) and (H_M3,a_M3) are integrally equivalent.")
    print("Scope: equivalence of the distinguished integral pairs only; central extension parameters (c,b,q) are not transported here.")
if __name__=="__main__":main()
