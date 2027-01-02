#!/usr/bin/env python3
"""AH.7.892: reconcile strict segment crossings with endpoint-inclusive diagram intersections."""
from pathlib import Path
import importlib.util
import sympy as sp

ROOT=Path(__file__).resolve().parents[1]
SOURCE=ROOT/"verificadores"/"tn_v_008_interstrand_crossing_audit.py"
spec=importlib.util.spec_from_file_location("audit",SOURCE)
audit=importlib.util.module_from_spec(spec);spec.loader.exec_module(audit)
inc=audit.inc;inv=audit.inv;T=audit.T
transport=inv.candidate.transport
PAIRS=(("A","B"),("A","C"),("B","C"))


def strict_count(states,pair,panel):
    left,right=pair
    p=states[panel][left];q=states[panel][right]
    count=0
    for i in range(len(p)-1):
        for j in range(len(q)-1):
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
    strict_initial={pair:strict_count(states,pair,"before") for pair in PAIRS}
    strict_final={pair:strict_count(states,pair,"after") for pair in PAIRS}
    geometric_initial={pair:len(transport.crossings(states["before"],pair)) for pair in PAIRS}
    geometric_final={pair:len(transport.crossings(states["after"],pair)) for pair in PAIRS}
    print("AH.7.892 endpoint-inclusive crossing reconciliation: PASS")
    print("Six marked endpoints are fixed and pairwise distinct.")
    print("Strict segment-interior crossing counts, initial:",strict_initial)
    print("Strict segment-interior crossing counts, final:",strict_final)
    print("Endpoint-inclusive geometric crossing counts, initial:",geometric_initial)
    print("Endpoint-inclusive geometric crossing counts, final:",geometric_final)
    assert geometric_initial=={pair:1 for pair in PAIRS},geometric_initial
    assert geometric_final=={pair:1 for pair in PAIRS},geometric_final
    assert strict_initial[("A","C")]==0 and strict_final[("A","C")]==1
    print("The initial A-C intersection is present geometrically but is not")
    print("strictly interior to a pair of subdivided segments; it is an endpoint")
    print("incidence at the subdivision level and must not be counted as absent.")
    print("This explains the strict-count change without claiming a parity obstruction.")
    print("The original AH.854 zero-contact assertion therefore already fails")
    print("at the initial boundary diagram for this segment-level predicate.")


if __name__=="__main__":
    main()
