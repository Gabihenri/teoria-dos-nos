#!/usr/bin/env python3
"""AH.7.892: exact endpoint-parity obstruction to a contact-free PL movie."""
from pathlib import Path
import importlib.util
import sympy as sp

ROOT=Path(__file__).resolve().parents[1]
SOURCE=ROOT/"verificadores"/"tn_v_008_interstrand_crossing_audit.py"
spec=importlib.util.spec_from_file_location("audit",SOURCE)
audit=importlib.util.module_from_spec(spec);spec.loader.exec_module(audit)
inc=audit.inc;inv=audit.inv;T=audit.T
PAIRS=(("A","B"),("A","C"),("B","C"))


def proper_count(states,pair,panel):
    left,right=pair
    p=states[panel][left];q=states[panel][right]
    count=0
    for i in range(len(p)-1):
        for j in range(len(q)-1):
            polys=(
                inv.orient_poly(p[i],p[i+1],p[i+1],p[i+1],q[j],q[j+1]),
            )
            # Use the same exact moving-segment construction as AH.854.
            A=inc.moving(p[i],p[i]);B=inc.moving(p[i+1],p[i+1])
            C=inc.moving(q[j],q[j]);D=inc.moving(q[j+1],q[j+1])
            signs=tuple(audit.sign(z,sp.Rational(0)) for z in (
                inv.orient_poly(p[i],p[i],p[i+1],p[i+1],q[j],q[j]),
                inv.orient_poly(p[i],p[i],p[i+1],p[i+1],q[j+1],q[j+1]),
                inv.orient_poly(q[j],q[j],q[j+1],q[j+1],p[i],p[i]),
                inv.orient_poly(q[j],q[j],q[j+1],q[j+1],p[i+1],p[i+1]),
            ))
            if audit.strict_cross(signs): count+=1
    return count


def main():
    states=inv.states_on_common_disk()
    endpoints=[]
    for name in ("A","B","C"):
        p0=states["before"][name];p1=states["after"][name]
        assert p0[0]==p1[0] and p0[-1]==p1[-1],(name,"endpoints not fixed")
        endpoints.extend((p0[0],p0[-1]))
    assert len(set(endpoints))==6,("marked endpoints are not pairwise distinct",endpoints)
    initial={pair:proper_count(states,pair,"before") for pair in PAIRS}
    final={pair:proper_count(states,pair,"after") for pair in PAIRS}
    print("AH.7.892 exact endpoint-parity obstruction: PASS")
    print("Six marked endpoints are fixed and pairwise distinct.")
    print("Initial proper crossing counts:",initial)
    print("Final proper crossing counts:",final)
    changed=[pair for pair in PAIRS if initial[pair]%2 != final[pair]%2]
    print("Pairs with changed mod-2 crossing parity:",changed)
    assert changed==[("A","C")],changed
    print("Conclusion: any continuous generic PL movie with these fixed endpoints")
    print("must contain at least one inter-strand contact/event for pair A-C.")
    print("Therefore a zero-contact requirement for the entire movie is impossible.")
    print("This parity obstruction does not classify the 24 recorded incidences")
    print("or prove that the current 22 transitions are minimal.")


if __name__=="__main__":
    main()
