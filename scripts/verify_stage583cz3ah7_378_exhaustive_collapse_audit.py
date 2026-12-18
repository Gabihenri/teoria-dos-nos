#!/usr/bin/env python3
"""AH.7.378: exhaustive small-size audit of relative collapses for ribbon thickenings."""
from collections import Counter
from itertools import permutations
import importlib.util
from pathlib import Path

ROOT = Path(__file__).resolve().parent
SPEC = importlib.util.spec_from_file_location(
    "ah7376", ROOT / "verify_stage583cz3ah7_376_relative_collapse_to_ribbon_spine.py"
)
COLLAPSE = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(COLLAPSE)
AH = COLLAPSE.THICKENING.AH


def perfect_matchings(items):
    """Yield all fixed-point-free pairings of a finite even ordered tuple."""
    items = tuple(items)
    if not items:
        yield ()
        return
    first = items[0]
    for j in range(1, len(items)):
        partner = items[j]
        rest = items[1:j] + items[j + 1:]
        for tail in perfect_matchings(rest):
            yield ((first, partner),) + tail


def permutation_cycles(mapping):
    unseen = set(mapping)
    cycles = []
    while unseen:
        start = min(unseen)
        current = start
        cycle = []
        while current in unseen:
            unseen.remove(current)
            cycle.append(current)
            current = mapping[current]
        if current != start:
            raise AssertionError("permutation orbit did not close")
        cycles.append(tuple(cycle))
    return tuple(cycles)


def connected_rotation_systems(edge_count):
    """Enumerate labeled (alpha,sigma) systems with connected underlying graph."""
    darts = tuple(range(2 * edge_count))
    for pairing in perfect_matchings(darts):
        alpha = {}
        for a, b in pairing:
            alpha[a] = b
            alpha[b] = a
        for image_tuple in permutations(darts):
            sigma = dict(zip(darts, image_tuple))
            vertex_cycles = permutation_cycles(sigma)
            try:
                AH.analyze_ribbon_patch(vertex_cycles, pairing)
            except ValueError as exc:
                if "must be connected" in str(exc):
                    continue
                raise
            yield vertex_cycles, pairing


def exhaustive_collapse_audit(max_edges=3):
    if not 1 <= max_edges <= 3:
        raise ValueError("the exhaustive audit is intentionally bounded to 1..3 edges")
    tested = 0
    failures = []
    genus_boundary_counts = Counter()
    max_triangles = 0
    for edge_count in range(1, max_edges + 1):
        for vertex_cycles, edge_pairs in connected_rotation_systems(edge_count):
            tested += 1
            ribbon = AH.analyze_ribbon_patch(vertex_cycles, edge_pairs)
            genus_boundary_counts[(ribbon["genus"], ribbon["boundary_components"])] += 1
            try:
                result = COLLAPSE.certify_relative_collapse(vertex_cycles, edge_pairs)
                if not result["certificate_replayed"]:
                    raise AssertionError("collapse certificate was not replayed")
                if result["spine"]["cycle_rank"] != edge_count - ribbon["vertices"] + 1:
                    raise AssertionError("spine cycle rank disagrees with graph rank")
                max_triangles = max(max_triangles, result["input"]["F"])
            except Exception as exc:  # retain a concrete reproducible counterexample
                failures.append({
                    "edge_count": edge_count,
                    "vertex_cycles": vertex_cycles,
                    "edge_pairs": edge_pairs,
                    "error": f"{type(exc).__name__}: {exc}",
                })
                if len(failures) >= 10:
                    break
        if len(failures) >= 10:
            break
    return {
        "max_edges": max_edges,
        "connected_rotation_systems_tested": tested,
        "failures": failures,
        "failure_count": len(failures),
        "genus_boundary_distribution": {
            f"g{g}_b{b}": count
            for (g, b), count in sorted(genus_boundary_counts.items())
        },
        "max_triangles_in_tested_instance": max_triangles,
        "claim_scope": (
            "finite exhaustive audit of labeled connected orientable rotation "
            "systems with at most three edges; not a proof for arbitrary size"
        ),
    }


def verify():
    report = exhaustive_collapse_audit(3)
    if report["failure_count"]:
        raise AssertionError(f"relative collapse counterexamples found: {report['failures']}")
    if report["connected_rotation_systems_tested"] == 0:
        raise AssertionError("enumerator tested no connected rotation systems")
    return report


if __name__ == "__main__":
    print(verify())
