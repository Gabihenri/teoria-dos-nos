#!/usr/bin/env python3
"""Exact AH.7.324 classification of six-label subsets of P({1,2,3})\{empty}."""
from itertools import combinations

BASE = (1, 2, 3)
LABELS = tuple(range(1, 1 << len(BASE)))


def comparable(a: int, b: int) -> bool:
    return (a & b) == a or (a & b) == b


def comparability_graph(vertices):
    vertices = tuple(vertices)
    edges = tuple(
        (a, b) for a, b in combinations(vertices, 2) if comparable(a, b)
    )
    return edges


def connected(vertices, edges):
    vertices = tuple(vertices)
    if not vertices:
        return False
    adjacency = {v: set() for v in vertices}
    for a, b in edges:
        adjacency[a].add(b)
        adjacency[b].add(a)
    seen = set()
    stack = [vertices[0]]
    while stack:
        v = stack.pop()
        if v not in seen:
            seen.add(v)
            stack.extend(adjacency[v] - seen)
    return seen == set(vertices)


def classify():
    rows = []
    for omitted in LABELS:
        chosen = tuple(v for v in LABELS if v != omitted)
        edges = comparability_graph(chosen)
        degrees = {
            v: sum(v in edge for edge in edges)
            for v in chosen
        }
        rows.append({
            "omitted": omitted,
            "vertices": chosen,
            "edges": edges,
            "edge_count": len(edges),
            "degrees": degrees,
            "connected": connected(chosen, edges),
        })
    return rows


def verify():
    rows = classify()
    assert len(rows) == 7
    assert all(row["connected"] for row in rows)

    # Removing the top label leaves exactly the six-cycle of singleton/pair incidences.
    without_top = next(row for row in rows if row["omitted"] == 7)
    assert without_top["edge_count"] == 6
    assert set(without_top["degrees"].values()) == {2}

    # Removing any proper nonempty label leaves the top label as a universal vertex.
    for row in rows:
        if row["omitted"] != 7:
            assert row["edge_count"] == 9
            assert row["degrees"][7] == 5

    return {
        "six_subsets_examined": len(rows),
        "all_comparability_graphs_connected": True,
        "omit_top": {
            "edge_count": without_top["edge_count"],
            "degree_sequence": sorted(without_top["degrees"].values()),
            "shape": "C6",
        },
        "omit_proper_label": {
            "cases": 6,
            "edge_count_each": 9,
            "top_label_degree": 5,
            "shape": "universal top vertex",
        },
    }


if __name__ == "__main__":
    print(verify())
