#!/usr/bin/env python3
"""AH.7.380: iterated boundary gluing, associativity and pairing order."""
import importlib.util
from pathlib import Path

PATH = Path(__file__).resolve().parent / "verify_stage583cz3ah7_379_gluing_surface_classification.py"
SPEC = importlib.util.spec_from_file_location("ah7380_379", PATH)
AH379 = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(AH379)


def topological_signature(result):
    counts = result["classification"]["counts"]
    return {
        "classification": result["classification"]["classification"],
        "orientable": result["classification"]["orientable"],
        "boundary_components": counts["boundary_components"],
        "euler_characteristic": counts["euler_characteristic"],
    }


def verify():
    # Gluing both boundary circles of two annuli gives a closed orientable
    # genus-one surface. This exercises simultaneous, disjoint pairings.
    double_torus = AH379.quotient_surface_complex(
        AH379._annulus("ta"), AH379._annulus("tb"),
        [(0, 0), (1, 1)], [0, 0],
    )
    assert topological_signature(double_torus) == {
        "classification": {"type": "orientable", "genus": 1},
        "orientable": True, "boundary_components": 0,
        "euler_characteristic": 0,
    }

    # Three annuli in a chain: compare (A glued B) glued C with
    # A glued (B glued C). Only topological invariants are compared;
    # cellular presentations need not be canonically identical.
    a, b, c = AH379._annulus("la"), AH379._annulus("lb"), AH379._annulus("lc")
    ab = AH379.quotient_surface_complex(a, b, [(0, 0)])
    left_associated = AH379.quotient_surface_complex(ab["complex"], c, [(0, 0)])

    a2, b2, c2 = AH379._annulus("ra"), AH379._annulus("rb"), AH379._annulus("rc")
    bc = AH379.quotient_surface_complex(b2, c2, [(0, 0)])
    right_associated = AH379.quotient_surface_complex(a2, bc["complex"], [(0, 0)])

    expected_chain = {
        "classification": {"type": "orientable", "genus": 0},
        "orientable": True, "boundary_components": 2,
        "euler_characteristic": 0,
    }
    assert topological_signature(left_associated) == expected_chain
    assert topological_signature(right_associated) == expected_chain
    assert topological_signature(left_associated) == topological_signature(right_associated)

    # Reordering two disjoint pairings must not change the topological type.
    x, y = AH379._annulus("ox"), AH379._annulus("oy")
    order_1 = AH379.quotient_surface_complex(x, y, [(0, 0), (1, 1)], [0, 0])
    x2, y2 = AH379._annulus("px"), AH379._annulus("py")
    order_2 = AH379.quotient_surface_complex(x2, y2, [(1, 1), (0, 0)], [0, 0])
    assert topological_signature(order_1) == topological_signature(order_2)

    assert len(ab["complex"]["boundary_components"]) == 2
    assert len(bc["complex"]["boundary_components"]) == 2
    return {
        "double_annulus": topological_signature(double_torus),
        "three_annuli_left_associated": topological_signature(left_associated),
        "three_annuli_right_associated": topological_signature(right_associated),
        "pairing_order_invariance": topological_signature(order_1),
        "status": "iterated gluing examples and topological invariants agree",
        "scope": "finite orientable compact polygonal surfaces; selected disjoint PL boundary-circle pairings",
    }


if __name__ == "__main__":
    print(verify())
