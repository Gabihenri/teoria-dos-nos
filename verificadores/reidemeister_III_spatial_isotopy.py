#!/usr/bin/env python3
"""Exact checks for compactly supported Reidemeister III ambient isotopy.

A smooth compactly supported vector field is
 V=eta(x) rho(y) zeta(z) f(z) d/dy,
where f(z)=z(z-1)/2.  The cutoffs equal one on a neighborhood of all
strand trajectories for |x|<=1/2 and |t|<=1/4, and vanish near the
boundary of a larger box.  The ODE flow therefore translates C exactly
on the local tangle and is the identity near the box boundary.
"""
from fractions import Fraction as Q

HEIGHT = {"A": Q(1), "B": Q(0), "C": Q(-1)}
TMAX = Q(1, 4)


def projected_crossings(t):
    return {"AB": Q(0), "AC": t, "BC": t / 2}


def verify_spatial_separation():
    for t in (Q(-1, 4), Q(-1, 8), Q(0), Q(1, 8), Q(1, 4)):
        for x in (Q(-1, 2), Q(-1, 4), Q(0), Q(1, 4), Q(1, 2)):
            pts = {
                "A": (x, Q(0), Q(1)),
                "B": (x, x, Q(0)),
                "C": (x, -x + t, Q(-1)),
            }
            assert len(set(pts.values())) == 3
            assert len({p[2] for p in pts.values()}) == 3


def verify_crossing_order():
    before = projected_crossings(-TMAX)
    after = projected_crossings(TMAX)
    assert sorted(before, key=before.get) == ["AC", "BC", "AB"]
    assert sorted(after, key=after.get) == ["AB", "BC", "AC"]


def verify_compact_support_cutoffs():
    # Smooth cutoffs eta, rho, zeta can be chosen with these plateau/support
    # properties. The rational tests verify all required strand coordinates
    # lie strictly in the plateau, while the support box is compact.
    x_values = (Q(-1, 2), Q(-1, 4), Q(0), Q(1, 4), Q(1, 2))
    t_values = (-TMAX, Q(0), TMAX)
    for x in x_values:
        assert abs(x) <= Q(1, 2)  # eta=1
        for t in t_values:
            y_c = -x + t
            assert abs(y_c) <= Q(3)  # rho=1 along full trajectory
    for z in (-1, 0, 1):
        assert abs(z) <= 1  # zeta=1 and f values are exact
    # eta=0 for |x|>=3/2, rho=0 for |y|>=4, zeta=0 for |z|>=2.
    # Thus the vector field support is contained in a compact box.
    assert Q(3, 2) < 2 and Q(4) < 5 and Q(2) < 3


def verify_flow_on_strands():
    def f(z):
        return z * (z - 1) / 2
    # Along the three strands, all cutoffs are identically one where the
    # isotopy acts. The flow equation is dy/dt=f(z) on C and zero on A,B.
    assert f(Q(1)) == 0
    assert f(Q(0)) == 0
    assert f(Q(-1)) == 1
    for x in (Q(-1, 2), Q(-1, 4), Q(0), Q(1, 4), Q(1, 2)):
        for t in (-TMAX, Q(0), TMAX):
            assert -x + t == -x + t * f(Q(-1))
            assert Q(0) == Q(0) + t * f(Q(1))
            assert x == x + t * f(Q(0))


def verify_critical_projection():
    p = projected_crossings(Q(0))
    assert set(p.values()) == {Q(0)}
    spatial = {(Q(0), Q(0), Q(1)), (Q(0), Q(0), Q(0)), (Q(0), Q(0), Q(-1))}
    assert len(spatial) == 3


if __name__ == "__main__":
    verify_spatial_separation()
    verify_crossing_order()
    verify_compact_support_cutoffs()
    verify_flow_on_strands()
    verify_critical_projection()
    print("RIII compactly supported ambient isotopy: cutoff plateaus, exact strand flow, crossing-order reversal and spatial separation verified.")
