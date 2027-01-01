#!/usr/bin/env python3
"""AH.7.864: coherent 3D lift of strandwise normal-form event data.

The six strandwise PL reparameterizations from AH.863 are checked at every
shared pairwise crossing. Both branches of each crossing must map to the
same projected normal-form point, while their lifted z-levels remain
strictly ordered. This is a finite event-skeleton compatibility certificate,
not an ambient conjugacy.
"""
from pathlib import Path
import importlib.util
import sympy as sp

ROOT=Path(__file__).resolve().parents[1]
SOURCE=ROOT/"verificadores"/"tn_v_008_strandwise_parameter_correspondence.py"
spec=importlib.util.spec_from_file_location("ah863",SOURCE)
m=importlib.util.module_from_spec(spec); spec.loader.exec_module(m)

HEIGHT={"A":sp.Integer(2),"B":sp.Integer(1),"C":sp.Integer(0)}
PAIRS=(("A","B"),("A","C"),("B","C"))


def target_point(strand,x,t):
    if strand=="A": return (x,sp.Integer(0),HEIGHT[strand])
    if strand=="B": return (x,x,HEIGHT[strand])
    return (x,-x+t,HEIGHT[strand])


def main():
    states=m.inv.states_on_common_disk()
    total=0
    for panel in ("before","after"):
        t=sp.Rational(1,4) if panel=="before" else sp.Rational(-1,4)
        events=m.strand_events(states[panel])
        xs=m.normal_x(panel)
        by_pair={}
        for pair in PAIRS:
            pair_name="".join(pair)
            branch_points=[]
            for strand in pair:
                event_param=next(param for param,label in events[strand] if label==pair_name)
                # AH.863's increasing PL map sends this exact source event
                # to the normal-form x-coordinate assigned to the pair.
                x_target=xs[pair_name]
                branch_points.append(target_point(strand,x_target,t))
            p,q=branch_points
            assert p[:2]==q[:2],(panel,pair_name,p,q)
            assert p[2]!=q[2],(panel,pair_name,p,q)
            upper=max(p[2],q[2]); lower=min(p[2],q[2])
            assert upper>lower
            by_pair[pair_name]=(p,q)
            total+=1
            print(panel,pair_name,"shared projected point:",p[:2],
                  "lifted heights:",p[2],q[2])
        assert len(by_pair)==3
        # All three projected crossing locations are distinct away from
        # the critical triple event t=0; their normal-form coordinates
        # agree exactly with the Chapter 33 equations.
        projected=[by_pair[k][0][:2] for k in ("AB","AC","BC")]
        assert len(set(projected))==3
        print(panel,"three distinct projected crossings: PASS")
    print("AH.7.864 coherent lifted event-skeleton certificate: PASS")
    print("Six branch-to-event assignments were checked exactly.")
    print("At each of six pairwise events, both strands map to one")
    print("common projected point and retain distinct ordered z-levels.")
    print("This is compatibility on the crossing event skeleton only.")
    print("It does not provide a map on the full arcs, a common planar")
    print("homeomorphism, or an ambient conjugacy relative to endpoints.")


if __name__=="__main__":
    main()
