#!/usr/bin/env python3
"""AH.7.850: exact finite-segment classification at same-strand algebraic events."""
from fractions import Fraction as Q
from pathlib import Path
import importlib.util
import sympy as sp

ROOT=Path(__file__).resolve().parents[1]
SOURCE=ROOT/"verificadores"/"tn_v_008_self_intersection_event_inventory.py"
spec=importlib.util.spec_from_file_location("inventory",SOURCE)
inventory=importlib.util.module_from_spec(spec); spec.loader.exec_module(inventory)
T=inventory.T


def sign_at_root(poly, root_poly, interval):
    """Exact sign of poly at the unique root of root_poly in interval."""
    poly=sp.Poly(poly,T); root_poly=sp.Poly(root_poly,T)
    lo,hi=map(sp.Rational,interval)
    if poly.is_zero: return 0
    gcd=sp.gcd(poly,root_poly)
    if gcd.degree()>0 and gcd.count_roots(lo,hi)>0:
        return 0
    # Refine a rational interval until poly has no zero inside it.
    for _ in range(256):
        if poly.count_roots(lo,hi)==0:
            value=poly.eval((lo+hi)/2)
            return 1 if value>0 else -1 if value<0 else 0
        mid=(lo+hi)/2
        if root_poly.eval(mid)==0:
            # Rational event root: exact substitution.
            value=poly.eval(mid)
            return 1 if value>0 else -1 if value<0 else 0
        if root_poly.count_roots(lo,mid)>0: hi=mid
        else: lo=mid
    raise AssertionError(("could not certify sign at algebraic root",str(poly),str(root_poly),interval))


def main():
    states=inventory.states_on_common_disk()
    checked=0; proper=0; endpoint=0; noncontact=0; unresolved=[]
    event_keys=set()
    for name in inventory.transport.LABELS:
        p0,p1=states["before"][name],states["after"][name]
        for i in range(len(p0)-1):
            for j in range(i+2,len(p0)-1):
                A0,A1=p0[i],p1[i]; B0,B1=p0[i+1],p1[i+1]
                C0,C1=p0[j],p1[j]; D0,D1=p0[j+1],p1[j+1]
                polys=(
                    inventory.orient_poly(A0,A1,B0,B1,C0,C1),
                    inventory.orient_poly(A0,A1,B0,B1,D0,D1),
                    inventory.orient_poly(C0,C1,D0,D1,A0,A1),
                    inventory.orient_poly(C0,C1,D0,D1,B0,B1),
                )
                for source in polys:
                    if source.is_zero: continue
                    for interval,mult in source.intervals(eps=sp.Rational(1,10**14)):
                        lo,hi=interval
                        if hi<=0 or lo>=1: continue
                        key=(name,i,j,tuple(map(str,interval)))
                        if key in event_keys: continue
                        event_keys.add(key)
                        signs=tuple(sign_at_root(p,source,interval) for p in polys)
                        checked+=1
                        if signs[0]*signs[1]<0 and signs[2]*signs[3]<0:
                            proper+=1
                        elif 0 in signs:
                            # A zero orientation may be outside the finite
                            # segment. Classify only if exact sign pattern
                            # excludes a proper crossing; endpoint contact
                            # requires a separate parameter-inclusion test.
                            if signs[0]*signs[1]<0 or signs[2]*signs[3]<0:
                                unresolved.append((name,i,j,interval,signs))
                            else:
                                noncontact+=1
                        else:
                            noncontact+=1
    assert not unresolved, unresolved[:5]
    print("AH.7.850 exact algebraic-event sign classification: PASS")
    print("Pair-event records classified:",checked)
    print("Proper self-intersections at event instants:",proper)
    print("Orientation-zero events excluded from proper crossing:",noncontact)
    print("Endpoint-contact parameter tests:",endpoint)
    print("No unresolved proper-crossing sign pattern.")
    print("Scope: zero orientation is not automatically a finite-segment contact;")
    print("the present certificate excludes proper crossings only and does not")
    print("yet classify every possible endpoint contact or prove an isotopy.")

if __name__=="__main__": main()
