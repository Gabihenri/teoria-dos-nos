#!/usr/bin/env python3
"""AH.7.368: certified gluing of genuine ribbon boundary components.

This stage certifies the reversed cyclic boundary identification and its
Euler/genus consequences. It deliberately does not claim to reconstruct the
quotient rotation system (alpha, sigma).
"""
import sys\nfrom pathlib import Path\nsys.path.insert(0, str(Path(__file__).resolve().parent))\nfrom verify_stage583cz3ah7_367_ribbon_patch_boundaries import analyze_ribbon_patch


def reverse_cycle(cycle):
    if not cycle:
        raise ValueError("boundary cycle must be nonempty")
    return tuple(reversed(cycle))


def certify_reversed_boundary_pairing(cycle_a, cycle_b, shift=0):
    a=tuple(cycle_a); b=tuple(cycle_b)
    if not a or not b:
        raise ValueError("boundary cycles must be nonempty")
    if len(a)!=len(b):
        raise ValueError("boundary cycles must have equal lengths")
    if len(set(a))!=len(a) or len(set(b))!=len(b):
        raise ValueError("each boundary cycle must have distinct states")
    n=len(a); k=shift % n
    # Orientation-reversing cyclic identification: a[i] <-> b[k-i].
    pairs=tuple((a[i],b[(k-i)%n]) for i in range(n))
    if len({x for x,_ in pairs})!=n or len({y for _,y in pairs})!=n:
        raise ValueError("boundary pairing is not bijective")
    return {"pairs":[list(p) for p in pairs],"length":n,"shift":k,
            "orientation":"reversing"}


def glue_surface_data(surface_a, surface_b, cycle_a, cycle_b, shift=0):
    """Glue one boundary circle of each connected orientable ribbon surface."""
    cert=certify_reversed_boundary_pairing(cycle_a,cycle_b,shift)
    for surface,cycle,name in ((surface_a,cycle_a,"A"),(surface_b,cycle_b,"B")):
        actual={tuple(c) for c in surface["boundary_cycles"]}
        if tuple(cycle) not in actual:
            raise ValueError(f"selected cycle is not a boundary component of patch {name}")
    g1=surface_a["genus"]; g2=surface_b["genus"]
    b1=surface_a["boundary_components"]; b2=surface_b["boundary_components"]
    chi1=surface_a["euler_characteristic"]; chi2=surface_b["euler_characteristic"]
    b=b1+b2-2
    chi=chi1+chi2
    numerator=2-b-chi
    if numerator<0 or numerator%2:
        raise ValueError("glued Euler data incompatible with connected orientable surface")
    genus=numerator//2
    if genus!=g1+g2:
        raise AssertionError("Euler genus disagrees with genus additivity")
    return {"boundary_pairing":cert["pairs"],"paired_length":cert["length"],
            "shift":cert["shift"],"vertices_before_quotient":surface_a["vertices"]+surface_b["vertices"],
            "edges_before_quotient":surface_a["edges"]+surface_b["edges"],
            "boundary_components":b,"euler_characteristic":chi,"genus":genus,
            "genus_sum_check":g1+g2,
            "scope":"boundary identification certificate and topological invariant; quotient (alpha,sigma) not reconstructed"}


def disk():
    return analyze_ribbon_patch([("a",),("b",)],[("a","b")])


def annulus():
    return analyze_ribbon_patch([("a","b")],[("a","b")])


def verify():
    d1=disk(); d2=disk(); a=annulus()
    dd=glue_surface_data(d1,d2,d1["boundary_cycles"][0],d2["boundary_cycles"][0])
    aa=glue_surface_data(a,a,a["boundary_cycles"][0],a["boundary_cycles"][1])
    assert (dd["genus"],dd["boundary_components"],dd["euler_characteristic"])==(0,0,2)
    assert (aa["genus"],aa["boundary_components"],aa["euler_characteristic"])==(0,2,0)
    return {"disk_plus_disk":{"genus":dd["genus"],"boundary_components":dd["boundary_components"],"chi":dd["euler_characteristic"]},
            "annulus_plus_annulus":{"genus":aa["genus"],"boundary_components":aa["boundary_components"],"chi":aa["euler_characteristic"]},
            "scope":"certifies reverse boundary pairing and genus additivity; no quotient rotation system"}


if __name__=="__main__":
    print(verify())
