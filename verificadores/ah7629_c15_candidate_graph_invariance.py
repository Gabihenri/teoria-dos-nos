#!/usr/bin/env python3
"""AH.7.629-C15: invariance of local candidate graphs under record order and positive germ rescaling."""
from fractions import Fraction
from pathlib import Path
from random import Random
import runpy

ROOT = Path(__file__).resolve().parents[1]
base = runpy.run_path(str(ROOT / "verificadores/ah7628_c15_candidate_partial_matching.py"))
MODELS = base["MODELS"]
records = base["records"]
candidate_graph = base["candidate_graph"]


def normalized_graph(graph):
    return {
        vertex: tuple(sorted((germ, tuple(sorted(neighbors))) for germ, neighbors in adjacency.items()))
        for vertex, adjacency in graph.items()
    }


def main():
    rng = Random(7629)
    models = total_records = transformations = 0
    for name, (H, a) in MODELS.items():
        rows = records(H)
        reference = normalized_graph(candidate_graph(rows))
        # Deterministic permutations preserve every record and incidence identity.
        for k in range(5):
            permuted = list(rows)
            rng.shuffle(permuted)
            observed = normalized_graph(candidate_graph(permuted))
            assert observed == reference, (name, "record-order dependence", k)
            transformations += 1
        # Positive rational rescaling preserves each oriented ray.
        for k in range(5):
            scaled = []
            for edge, slot, vertex, direction in rows:
                factor = Fraction(k + 2, k + 1)
                scaled.append((edge, slot, vertex, tuple(x * factor for x in direction)))
            observed = normalized_graph(candidate_graph(scaled))
            assert observed == reference, (name, "positive-rescaling dependence", k)
            transformations += 1
        models += 1
        total_records += len(rows)
        print(f"{name}: {len(rows)} records; candidate graph invariant under 5 order permutations and 5 positive rescalings.")
    print(f"PASS: {models} models; {total_records} enriched endpoint records; {transformations} deterministic transformations.")
    print("Conclusion: the finite opposite-ray candidate graph depends on oriented ray classes, not record order or positive rational parametrization of individual germs.")
    print("Scope: finite AH.583 data; this does not establish invariance under arbitrary coordinate changes or topological equivalence.")


if __name__ == "__main__":
    main()
