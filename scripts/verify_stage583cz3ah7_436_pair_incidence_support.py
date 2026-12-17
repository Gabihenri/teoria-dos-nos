#!/usr/bin/env python3
"""AH.7.436: incidence support graph of the eight nonzero-residual edge pairs."""
import importlib.util
from collections import Counter, defaultdict
from pathlib import Path

HERE = Path(__file__).resolve().parent
SPEC = importlib.util.spec_from_file_location(
    "ah7435_for_436", HERE / "verify_stage583cz3ah7_435_nonzero_pair_decomposition.py"
)
AH435 = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(AH435)

BASE_TREE = {
    (0, 2), (1, 3), (2, 3), (2, 4), (2, 7), (4, 5), (6, 7)
}


def support_structure(profiles):
    pair_edges = [
        tuple(tuple(edge) for edge in profile["edges"])
        for profile in profiles
    ]
    incidence = Counter(edge for pair in pair_edges for edge in pair)
    adjacency = defaultdict(set)
    for a, b in pair_edges:
        adjacency[a].add(b)
        adjacency[b].add(a)

    components = []
    unseen = set(adjacency)
    while unseen:
        start = min(unseen)
        stack, component = [start], set()
        while stack:
            node = stack.pop()
            if node in component:
                continue
            component.add(node)
            stack.extend(adjacency[node] - component)
        unseen -= component
        components.append(sorted(component))

    pair_class_counts = Counter(profile["pair_type"] for profile in profiles)
    tree_incidence = sum(count for edge, count in incidence.items() if edge in BASE_TREE)
    chord_incidence = sum(count for edge, count in incidence.items() if edge not in BASE_TREE)

    return {
        "distinct_pairs": len(pair_edges),
        "distinct_support_edges": len(incidence),
        "edge_incidence_counts": [
            {"edge": list(edge), "kind": "tree" if edge in BASE_TREE else "chord",
             "pair_incidence": incidence[edge]}
            for edge in sorted(incidence)
        ],
        "pair_type_counts": dict(sorted(pair_class_counts.items())),
        "tree_edge_incidences": tree_incidence,
        "chord_incidences": chord_incidence,
        "support_graph_components": [
            {"edge_nodes": [list(edge) for edge in component],
             "node_count": len(component)}
            for component in components
        ],
        "support_graph_component_sizes": sorted(
            (len(component) for component in components), reverse=True
        ),
        "maximum_edge_pair_degree": max(map(len, adjacency.values()), default=0),
        "scope": (
            "Incidence graph whose vertices are the seven distinct perturbed graph "
            "edges and whose links are the eight edge-pairs with nonzero scalar "
            "residuals. Tree/chord labels are relative to AH.421. Finite descriptive "
            "combinatorics only; not causal or topological invariance."
        ),
    }


def verify():
    prior = AH435.verify()
    result = support_structure(prior["profiles"])
    if result["distinct_pairs"] != 8 or result["distinct_support_edges"] != 7:
        raise AssertionError("support structure disagrees with AH.7.435")
    if result["support_graph_component_sizes"] != [5, 2]:
        raise AssertionError("unexpected connected-component structure")
    return result


if __name__ == "__main__":
    print(verify())
