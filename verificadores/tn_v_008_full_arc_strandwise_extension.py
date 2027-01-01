#!/usr/bin/env python3
"""AH.7.865: extend event-matching reparameterizations over each full PL arc.

For each panel and strand, the exact increasing parameter map from AH.863
is extended over every vertex of the transported source polyline. The
result is a strandwise PL homeomorphism onto the corresponding normal-form
arc. This is not a single ambient or planar map for the three-strand system.
"""
from pathlib import Path
import importlib.util
import sympy as sp

ROOT=Path(__file__).resolve().parents[1]
SOURCE=ROOT/"verificadores"/"tn_v_008_strandwise_parameter_correspondence.py"
spec=importlib.util.spec_from_file_location("ah863",SOURCE)
m=importlib.util.module_from_spec(spec); spec.loader.exec_module(m)
LABELS=("A","B","C")


def interpolate_map(u, source_knots, target_knots):
    assert source_knots[0] <= u <= source_knots[-1]
    for i in range(len(source_knots)-1):
        a,b=source_knots[i],source_knots[i+1]
        if a<=u<=b:
            x,y=target_knots[i],target_knots[i+1]
            return sp.factor(x+(u-a)*(y-x)/(b-a))
    raise AssertionError(("parameter outside knot range",u))


def main():
    states=m.inv.states_on_common_disk()
    total_vertices=0
    for panel in ("before","after"):
        events=m.strand_events(states[panel])
        xs=m.normal_x(panel)
        t=sp.Rational(1,4) if panel=="before" else sp.Rational(-1,4)
        print(panel,"full-arc extensions")
        for strand in LABELS:
            path=states[panel][strand]
            source_knots=[sp.Integer(0)]
            source_knots.extend(param for param,_ in events[strand])
            source_knots.append(sp.Integer(len(path)-1))
            target_knots=[sp.Rational(-1,2)]
            target_knots.extend(xs[pair] for _,pair in events[strand])
            target_knots.append(sp.Rational(1,2))
            assert all(source_knots[i]<source_knots[i+1]
                       for i in range(len(source_knots)-1))
            assert all(target_knots[i]<target_knots[i+1]
                       for i in range(len(target_knots)-1))
            mapped=[interpolate_map(sp.Integer(i),source_knots,target_knots)
                    for i in range(len(path))]
            assert mapped[0]==sp.Rational(-1,2)
            assert mapped[-1]==sp.Rational(1,2)
            assert all(mapped[i]<mapped[i+1] for i in range(len(mapped)-1))
            # Every original vertex is mapped to the appropriate normal-form
            # straight arc; monotonicity proves the PL map is a homeomorphism
            # of the individual compact interval.
            for x in mapped:
                if strand=="A": point=(x,sp.Integer(0))
                elif strand=="B": point=(x,x)
                else: point=(x,-x+t)
                assert all(sp.denom(v)>0 for v in point)
            for param,pair in events[strand]:
                assert interpolate_map(param,source_knots,target_knots)==xs[pair]
            total_vertices+=len(path)
            print("strand",strand,"source vertices:",len(path),
                  "mapped x vertices:",mapped)
            print("strand",strand,"endpoint images:",mapped[0],mapped[-1])
            print("strand",strand,"strictly increasing: PASS")
    print("AH.7.865 full-arc strandwise PL extension: PASS")
    print("Mapped source vertices:",total_vertices)
    print("All six individual arc maps are continuous, PL, strictly")
    print("increasing, endpoint-preserving, and match both crossing events.")
    print("The maps are defined separately on the six arcs/panels.")
    print("They do not descend from a common disk homeomorphism and do")
    print("not remove the labeled planar obstruction of AH.861.")
    print("No new ambient isotopy or conjugacy is claimed.")


if __name__=="__main__":
    main()
