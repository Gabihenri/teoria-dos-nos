#!/usr/bin/env python3
"""AH.7.378: end-to-end ribbon-to-surface classification bridge."""
import importlib.util
from pathlib import Path


def load(name, module_name):
    path = Path(__file__).resolve().parent / name
    spec = importlib.util.spec_from_file_location(module_name, path)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


AH375 = load("verify_stage583cz3ah7_375_ribbon_to_cw_gluing.py", "ah7378_375")
AH377 = load("verify_stage583cz3ah7_377_surface_classification.py", "ah7378_377")


def classify_ribbon_surface(vertex_cycles, edge_pairs):
    """Construct the explicit CW thickening, then independently classify it."""
    adapted = AH375.ribbon_to_cw_complex(vertex_cycles, edge_pairs)
    classification = AH377.classify_surface(adapted["complex"])
    ribbon = adapted["source_presentation"]["ribbon"]
    if classification["counts"]["euler_characteristic"] != ribbon["euler_characteristic"]:
        raise AssertionError("ribbon and CW Euler characteristics disagree")
    if classification["counts"]["boundary_components"] != ribbon["boundary_components"]:
        raise AssertionError("ribbon and CW boundary counts disagree")
    return {
        "surface": classification,
        "ribbon_invariants": {
            "vertices": ribbon["vertices"],
            "bands": ribbon["bands"],
            "boundary_components": ribbon["boundary_components"],
            "euler_characteristic": ribbon["euler_characteristic"],
        },
        "cross_checks": {
            "euler_characteristic": "agree",
            "boundary_component_count": "agree",
        },
    }


def verify():
    examples = {
        "disk": ([("a",), ("b",)], [("a", "b")],
                 {"type": "orientable", "genus": 0}, 1, 1),
        "annulus": ([("a", "b")], [("a", "b")],
                    {"type": "orientable", "genus": 0}, 2, 0),
        "torus": ([("a", "b", "A", "B")],
                  [("a", "A"), ("b", "B")],
                  {"type": "orientable", "genus": 1}, 1, -1),
    }
    results = {}
    for name, (vertices, bands, expected, boundary_count, chi) in examples.items():
        result = classify_ribbon_surface(vertices, bands)
        assert result["surface"]["classification"] == expected, (name, result)
        assert result["surface"]["counts"]["boundary_components"] == boundary_count
        assert result["surface"]["counts"]["euler_characteristic"] == chi
        results[name] = {
            "classification": result["surface"]["classification"],
            "counts": result["surface"]["counts"],
            "cross_checks": result["cross_checks"],
        }
    return {
        "examples": results,
        "status": "ribbon-to-CW-to-surface classification passed",
        "scope": "orientable ribbon thickenings represented by AH.7.373 finite disk-and-band CW data",
    }


if __name__ == "__main__":
    print(verify())
