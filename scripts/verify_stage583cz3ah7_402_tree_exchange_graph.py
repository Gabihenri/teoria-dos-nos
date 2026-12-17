#!/usr/bin/env python3
"""AH.7.402: exchange graph of the eight maximal trees in the AH.386 gluing graph."""
from collections import deque
import importlib.util
from itertools import combinations
from pathlib import Path

HERE = Path(__file__).resolve().parent
SPEC = importlib.util.spec_from_file_location(
    "ah7402_401", HERE / "verify_stage583cz3ah7_401_all_graph_tree_maps.py"
)
AH401 = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(AH401)
AH386 = AH401.AH386


def _exchange_graph(trees):
    adjacency = {i: [] for i in range(len(trees))}
    exchanges = []
    for i, j in combinations(range(len(trees)), 2):
        removed = sorted(trees[i] - trees[j])
        added = sorted(trees[j] - trees[i])
        if len(removed) == len(added) == 1:
            adjacency[i].append(j)
            adjacency[j].append(i)
            exchanges.append({
                "source_tree": i,
                "target_tree": j,
                "removed_edge": removed[0],
                "added_edge": added[0],
            })
    return adjacency, exchanges


def _distances(adjacency, root):
    distance = {root: 0}
    queue = deque([root])
    while queue:
        current = queue.popleft()
        for nxt in adjacency[current]:
            if nxt not in distance:
                distance[nxt] = distance[current] + 1
                queue.append(nxt)
    return distance


def verify():
    surfaces, gluings = AH386._graph_fixture()
    trees = AH401._all_graph_trees(len(surfaces), gluings)
    trees = sorted((tuple(sorted(tree)) for tree in trees))
    if len(trees) != 8:
        raise AssertionError(f"expected eight maximal trees, got {len(trees)}")
    adjacency, exchanges = _exchange_graph([set(tree) for tree in trees])
    distances = _distances(adjacency, 0)
    if len(distances) != len(trees):
        raise AssertionError("maximal-tree exchange graph is disconnected")
    degree_sequence = sorted(len(adjacency[i]) for i in adjacency)
    if degree_sequence != [3, 3, 3, 3, 3, 3, 3, 3]:
        raise AssertionError(f"unexpected exchange-graph degree sequence: {degree_sequence}")
    if len(exchanges) != 12:
        raise AssertionError(f"expected 12 elementary exchanges, got {len(exchanges)}")
    return {
        "gluing_graph_vertices": len(surfaces),
        "gluing_graph_edges": len(gluings),
        "maximal_tree_count": len(trees),
        "maximal_trees": [list(tree) for tree in trees],
        "elementary_exchange_count": len(exchanges),
        "exchange_graph_degree_sequence": degree_sequence,
        "exchange_graph_connected": True,
        "distances_from_canonical_tree": {str(k): v for k, v in distances.items()},
        "diameter": max(distances.values()),
        "elementary_exchanges": exchanges,
        "scope": (
            "Combinatorial exchange graph of maximal trees for the fixed AH.386 "
            "four-vertex/five-edge gluing multigraph. Connectivity reduces the "
            "future Nielsen-basis comparison to elementary edge exchanges; it "
            "does not itself certify group-presentation Nielsen transformations."
        ),
    }


if __name__ == "__main__":
    print(verify())
