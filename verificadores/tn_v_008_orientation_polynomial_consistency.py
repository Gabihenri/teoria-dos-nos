#!/usr/bin/env python3
"""Independent audit: compare stored orientation polynomials with the actual PL movie."""
from pathlib import Path
import importlib.util
import sympy as sp

ROOT=Path(__file__).resolve().parents[1]
AUD=ROOT/"verificadores"/"tn_v_008_interstrand_crossing_audit.py"
spec=importlib.util.spec_from_file_location("audit",AUD)
audit=importlib.util.module_from_spec(spec); spec.loader.exec_module(audit)
inc=audit.inc; inv=audit.inv; T=audit.T
PAIRS=(("A","B"),("A","C"),("B","C"))


def direct_orientation_poly(a0,a1,b0,b1,c0,c1):
    """Compute det(B(t)-A(t), C(t)-A(t)) from actual endpoint interpolation."""
    A=inc.moving(a0,a1); B=inc.moving(b0,b1); C=inc.moving(c0,c1)
    expr=sp.expand((B[0]-A[0])*(C[1]-A[1])-(B[1]-A[1])*(C[0]-A[0]))
    return sp.Poly(expr,T)


def main():
    states=inv.states_on_common_disk()
    checked=0; equal=0; start_equal=0; end_equal=0
    mismatches=[]
    for left,right in PAIRS:
        p0,p1=states["before"][left],states["after"][left]
        q0,q1=states["before"][right],states["after"][right]
        for i in range(len(p0)-1):
            for j in range(len(q0)-1):
                args=(
                    (p0[i],p1[i],p0[i+1],p1[i+1],q0[j],q1[j]),
                    (p0[i],p1[i],p0[i+1],p1[i+1],q0[j+1],q1[j+1]),
                    (q0[j],q1[j],q0[j+1],q1[j+1],p0[i],p1[i]),
                    (q0[j],q1[j],q0[j+1],q1[j+1],p0[i+1],p1[i+1]),
                )
                for k,arg in enumerate(args):
                    legacy=inv.orient_poly(*arg)
                    direct=direct_orientation_poly(*arg)
                    checked+=1
                    same=sp.Poly(legacy,T)==sp.Poly(direct,T)
                    equal+=int(same)
                    s0=sp.simplify(legacy.eval(0)-direct.eval(0))==0
                    s1=sp.simplify(legacy.eval(1)-direct.eval(1))==0
                    start_equal+=int(s0); end_equal+=int(s1)
                    if not same and len(mismatches)<30:
                        mismatches.append((left+right,i,j,k,
                            tuple(map(str,legacy.all_coeffs())),
                            tuple(map(str,direct.all_coeffs())),
                            str(legacy.eval(0)),str(direct.eval(0)),
                            str(legacy.eval(1)),str(direct.eval(1))))
    print("AH.854 orientation-polynomial consistency audit: DIAGNOSTIC")
    print("Orientation polynomials checked:",checked)
    print("Exact polynomial matches:",equal)
    print("Exact equality at t=0:",start_equal)
    print("Exact equality at t=1:",end_equal)
    print("Polynomial mismatches:",checked-equal)
    for row in mismatches:
        print("POLYNOMIAL_MISMATCH pair/i/j/orientation, legacy coeffs, direct coeffs, endpoints:",row)
    print("No source assertion or acceptance condition was changed.")
    print("The direct polynomial is computed from A(t)=A0+t(A1-A0),")
    print("B(t)=B0+t(B1-B0), C(t)=C0+t(C1-C0), not from an assumed velocity convention.")


if __name__=="__main__":
    main()
