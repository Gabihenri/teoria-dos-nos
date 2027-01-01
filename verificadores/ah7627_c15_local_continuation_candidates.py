#!/usr/bin/env python3
"""AH.7.627-C15: classify finite local continuation candidates without overclaiming topology."""
from collections import Counter, defaultdict
from itertools import combinations
from pathlib import Path
import runpy

ROOT = Path(__file__).resolve().parents[1]
base = runpy.run_path(str(ROOT / "verificadores/ah7626_c15_local_quotient_germ_reconstruction.py"))
inc = runpy.run_path(str(ROOT / "verificadores/ah7611_c15_component_endpoint_incidence.py"))
germ_class = base["germ_class"]
MODELS = base["MODELS"]
edges_fn = base["edges_fn"]
torus = base["torus"]
sub = base["sub"]


def records(H):
    rows = []
    for edge_id, (p, q) in enumerate(edges_fn(H)):
        d = sub(q, p)
        assert any(d)
        rows.append((edge_id, 0, torus(p), d))
        rows.append((edge_id, 1, torus(q), tuple(-x for x in d)))
    return rows


def local_continuation_data(rows):
    grouped = defaultdict(list)
    for edge, slot, vertex, direction in rows:
        grouped[vertex].append((edge, slot, direction))
    output = {}
    totals = Counter()
    for vertex, germs in grouped.items():
        partner_count = {(e, s): 0 for e, s, _ in germs}
        pair_types = Counter()
        for a, b in combinations(germs, 2):
            kind = germ_class(a[2], b[2])
            pair_types[kind] += 1
            if kind == "opposite-ray":
                partner_count[(a[0], a[1])] += 1
                partner_count[(b[0], b[1])] += 1
        degree_classes = Counter(
            "isolated" if n == 0 else "unique-candidate" if n == 1 else "ambiguous"
            for n in partner_count.values()
        )
        # Every candidate pair contributes one to each endpoint's candidate degree.
        assert sum(partner_count.values()) == 2 * pair_types["opposite-ray"]
        output[vertex] = (tuple(sorted(pair_types.items())), tuple(sorted(degree_classes.items())))
        totals.update(degree_classes)
    return output, totals


def main():
    n_models = n_vertices = n_germs = n_candidate_pairs = 0
    aggregate = Counter()
    for name, (H, a) in MODELS.items():
        rows = records(H)
        reconstructed, totals = local_continuation_data(rows)
        # Independent baseline from direct endpoint construction in AH.613.
        direct = []
        for vertex, germs in runpy.run_path(str(ROOT / "verificadores/ah7613_c15_local_germ_orientation.py"))["vertex_germs"](H).items():
            direct.extend((edge, slot, vertex, direction) for edge, slot, direction in germs)
        baseline, baseline_totals = local_continuation_data(direct)
        assert reconstructed == baseline, (name, "vertexwise continuation classification mismatch")
        assert totals == baseline_totals
        n_models += 1
        n_vertices += len(reconstructed)
        n_germs += len(rows)
        n_candidate_pairs += sum(dict(v[0]).get("opposite-ray", 0) for v in reconstructed.values())
        aggregate.update(totals)
        print(f"{name}: {len(reconstructed)} quotient vertices; {len(rows)} germs; candidate-pair total={sum(dict(v[0]).get('opposite-ray', 0) for v in reconstructed.values())}; germ degrees={dict(sorted(totals.items()))}.")
    print(f"PASS: {n_models} models, {n_vertices} quotient vertices, {n_germs} germs, {n_candidate_pairs} opposite-ray candidate pairs.")
    print(f"PASS: per-germ candidate degrees classified as isolated/unique-candidate/ambiguous: {dict(sorted(aggregate.items()))}.")
    print("Interpretation: a unique opposite-ray partner is only a combinatorial local continuation candidate; ambiguous means multiple candidates; same-ray and non-collinear incidences remain distinct.")
    print("Scope: finite AH.583 edge enumeration only. No proof of topological continuation, smoothness, transverse crossing, complete vertex links, or global CW topology.")


if __name__ == "__main__":
    main()
