#!/usr/bin/env python3
"""AH.7.364: certify orientation-reversing matches of ribbon boundary cycles.

This stage certifies boundary-cycle correspondence and the resulting topological
Euler/genus prediction. It deliberately does not quotient darts or claim to
reconstruct the glued ribbon rotation system.
"""


def reverse_cyclic_match(cycle_a, cycle_b, offset=0):
    a, b = tuple(cycle_a), tuple(cycle_b)
    if not a or not b:
        raise ValueError("boundary cycles must be nonempty")
    if len(a) != len(set(a)) or len(b) != len(set(b)):
        raise ValueError("a boundary cycle cannot repeat a boundary state")
    if len(a) != len(b):
        raise ValueError("boundary cycles need a common subdivision before matching")
    n = len(a)
    if not isinstance(offset, int) or not 0 <= offset < n:
        raise ValueError("offset must be an integer in [0,n)")
    pairs = tuple((a[i], b[(offset-i) % n]) for i in range(n))
    if len({x for x, _ in pairs}) != n or len({y for _, y in pairs}) != n:
        raise ValueError("boundary correspondence is not bijective")
    return pairs


def certify_gluing(surface_a, surface_b, cycle_a, cycle_b, offset=0):
    """surface=(genus, boundary_components), both connected and orientable."""
    for label, surface in (("A", surface_a), ("B", surface_b)):
        if len(surface) != 2:
            raise ValueError(f"surface {label} must be (genus, boundary_components)")
        g, b = surface
        if not isinstance(g, int) or not isinstance(b, int) or g < 0 or b < 1:
            raise ValueError(f"surface {label} needs integer genus>=0 and boundary count>=1")
    if not isinstance(cycle_a, (tuple, list)) or not isinstance(cycle_b, (tuple, list)):
        raise ValueError("boundary cycles must be ordered sequences")
    correspondence = reverse_cyclic_match(cycle_a, cycle_b, offset)
    ga, ba = surface_a
    gb, bb = surface_b
    result = {
        "boundary_correspondence": [list(pair) for pair in correspondence],
        "matched_cycle_length": len(correspondence),
        "orientation": "reversing",
        "predicted_genus": ga + gb,
        "predicted_boundary_components": ba + bb - 2,
        "predicted_euler_characteristic": (2 - 2*ga - ba) + (2 - 2*gb - bb),
        "scope": "topological gluing certificate; not a quotient ribbon-map reconstruction",
    }
    if result["predicted_boundary_components"] < 0:
        raise ValueError("invalid boundary count after gluing")
    chi_check = 2 - 2*result["predicted_genus"] - result["predicted_boundary_components"]
    if chi_check != result["predicted_euler_characteristic"]:
        raise AssertionError("Euler characteristic mismatch")
    return result


def fixtures():
    # Two annuli glued along one boundary circle yield an annulus.
    annuli = certify_gluing((0, 2), (0, 2),
                            ("a0", "a1", "a2", "a3"),
                            ("b0", "b1", "b2", "b3"), offset=0)
    # A once-punctured torus glued to a disk along their sole boundary yields
    # a closed torus. Equal-length cycles represent already matched subdivisions.
    punctured_torus_disk = certify_gluing((1, 1), (0, 1),
                            ("t0", "t1", "t2", "t3"),
                            ("d0", "d1", "d2", "d3"), offset=1)
    # Two pairs of pants glued along one boundary yield genus zero, b=4.
    pants = certify_gluing((0, 3), (0, 3),
                            ("p0", "p1", "p2"),
                            ("q0", "q1", "q2"), offset=2)
    assert (annuli["predicted_genus"], annuli["predicted_boundary_components"],
            annuli["predicted_euler_characteristic"]) == (0, 2, 0)
    assert (punctured_torus_disk["predicted_genus"],
            punctured_torus_disk["predicted_boundary_components"],
            punctured_torus_disk["predicted_euler_characteristic"]) == (1, 0, 0)
    assert (pants["predicted_genus"], pants["predicted_boundary_components"],
            pants["predicted_euler_characteristic"]) == (0, 4, -2)
    return {"annulus_plus_annulus": annuli,
            "once_punctured_torus_plus_disk": punctured_torus_disk,
            "pair_of_pants_plus_pair_of_pants": pants}


def verify():
    f = fixtures()
    return {
        "fixtures": {name: {k: v for k, v in result.items()
                            if k not in ("boundary_correspondence", "scope")}
                     for name, result in f.items()},
        "formula": "g=gA+gB; b=bA+bB-2; chi=chiA+chiB",
        "correspondence": "cyclic order reversed, with arbitrary offset",
        "limitations": ["equal boundary subdivision required",
                        "does not construct quotient darts or new vertex rotations",
                        "does not claim a glued ribbon map"],
    }


if __name__ == "__main__":
    print(verify())
