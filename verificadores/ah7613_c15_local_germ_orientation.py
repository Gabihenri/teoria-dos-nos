#!/usr/bin/env python3
"""AH.7.613-C15: exact local germ-orientation classification at quotient vertices."""
from collections import Counter, defaultdict
from fractions import Fraction as Q
from itertools import combinations
from pathlib import Path
import runpy

ROOT = Path(__file__).resolve().parents[1]
base = runpy.run_path(str(ROOT / "verificadores/ah7611_c15_component_endpoint_incidence.py"))
MODELS = base["MODELS"]
edges_fn = base["edges_fn"]
torus = base["torus"]


def sub(p, q):
    return tuple(Q(p[i]) - Q(q[i]) for i in range(4))


def scalar_ratio(u, v):
    """Return c with v=c*u if it exists; otherwise None."""
    pivot = next((i for i, x in enumerate(u) if x), None)
    if pivot is None:
        return Q(0) if all(x == 0 for x in v) else None
    c = v[pivot] / u[pivot]
    return c if all(v[i] == c * u[i] for i in range(4)) else None


def germ_class(u, v):
    c = scalar_ratio(u, v)
    if c is None:
        return "non-collinear"
    if c > 0:
        return "same-ray"
    if c < 0:
        return "opposite-ray"
    raise AssertionError("zero tangent germ")


def vertex_germs(H):
    by_vertex = defaultdict(list)
    for edge_id, (p, q) in enumerate(edges_fn(H)):
        v = sub(q, p)
        assert any(v)
        # A germ points from its endpoint into the segment.
        by_vertex[torus(p)].append((edge_id, 0, v))
        by_vertex[torus(q)].append((edge_id, 1, tuple(-x for x in v)))
    return by_vertex


def main():
    total = Counter()
    for name, (H, a) in MODELS.items():
        by_vertex = vertex_germs(H)
        counts = Counter()
        tested_pairs = 0
        for vertex, germs in by_vertex.items():
            # Slots, not just edge IDs, identify incidences; loops retain two germs.
            assert len({(edge, slot) for edge, slot, _ in germs}) == len(germs)
            for first, second in combinations(germs, 2):
                edge1, slot1, u = first
                edge2, slot2, v = second
                kind = germ_class(u, v)
                counts[kind] += 1
                tested_pairs += 1
                if kind == "opposite-ray":
                    # Exact local straight continuation: positive lengths in
                    # opposite directions from the common quotient vertex.
                    assert scalar_ratio(u, v) < 0
                elif kind == "same-ray":
                    assert scalar_ratio(u, v) > 0
                else:
                    assert scalar_ratio(u, v) is None
        total.update(counts)
        print(
            f"{name}: {len(by_vertex)} quotient endpoint classes; "
            f"{sum(map(len, by_vertex.values()))} endpoint germs; "
            f"{tested_pairs} unordered germ pairs; {dict(sorted(counts.items()))}."
        )
    print("PASS: every pair of enumerated endpoint germs has exactly one rational local direction class.")
    print("Interpretation: opposite rays are candidates for straight continuation; same rays indicate overlap direction; non-collinear pairs are corners/non-collinear incidences.")
    print("Scope: tangent-germ classification in the finite AH.583 segment enumeration only.")
    print("No claim of global edge maximality, embedded vertex-link completeness, or CW-completeness.")


if __name__ == "__main__":
    main()
