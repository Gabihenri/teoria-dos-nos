#!/usr/bin/env python3
"""AH.7.412: deterministic fundamental cycle basis of the maximal-tree exchange graph."""
import importlib.util
from collections import deque
from pathlib import Path

HERE = Path(__file__).resolve().parent
SPEC = importlib.util.spec_from_file_location(
    "ah7412_402", HERE / "verify_stage583cz3ah7_402_tree_exchange_graph.py"
)
AH402 = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(AH402)


def _gf2_rank(rows):
    matrix = [list(map(int, row)) for row in rows]
    if not matrix:
        return 0
    rank = 0
    columns = len(matrix[0])
    for column in range(columns):
        pivot = next((i for i in range(rank, len(matrix)) if matrix[i][column]), None)
        if pivot is None:
            continue
        matrix[rank], matrix[pivot] = matrix[pivot], matrix[rank]
        for i in range(len(matrix)):
            if i != rank and matrix[i][column]:
                matrix[i] = [a ^ b for a, b in zip(matrix[i], matrix[rank])]
        rank += 1
        if rank == len(matrix):
            break
    return rank


def _tree_path(parent, source, target):
    source_chain = []
    cursor = source
    while cursor is not None:
        source_chain.append(cursor)
        cursor = parent[cursor]
    target_chain = []
    cursor = target
    while cursor not in set(source_chain):
        target_chain.append(cursor)
        cursor = parent[cursor]
    lca = cursor
    left = source_chain[:source_chain.index(lca) + 1]
    return left + list(reversed(target_chain))


def verify():
    graph = AH402.verify()
    vertices = list(range(graph["maximal_tree_count"]))
    edges = sorted(
        (min(x["source_tree"], x["target_tree"]),
         max(x["source_tree"], x["target_tree"]))
        for x in graph["elementary_exchanges"]
    )
    if len(set(edges)) != len(edges):
        raise AssertionError("exchange graph contains duplicate undirected edges")
    adjacency = {v: [] for v in vertices}
    for a, b in edges:
        adjacency[a].append(b)
        adjacency[b].append(a)
    for v in vertices:
        adjacency[v].sort()

    root = 0
    parent = {root: None}
    queue = deque([root])
    tree_edges = set()
    while queue:
        current = queue.popleft()
        for nxt in adjacency[current]:
            if nxt not in parent:
                parent[nxt] = current
                tree_edges.add((min(current, nxt), max(current, nxt)))
                queue.append(nxt)
    if len(parent) != len(vertices):
        raise AssertionError("exchange graph is not connected")

    non_tree_edges = [edge for edge in edges if edge not in tree_edges]
    cycles = []
    for edge in non_tree_edges:
        a, b = edge
        vertices_on_path = _tree_path(parent, a, b)
        cycle_edges = []
        for x, y in zip(vertices_on_path, vertices_on_path[1:]):
            cycle_edges.append((min(x, y), max(x, y)))
        cycle_edges.append(edge)
        if len(vertices_on_path) != len(set(vertices_on_path)):
            raise AssertionError(f"tree path is not simple for chord {edge}")
        if len(cycle_edges) < 3 or len(set(cycle_edges)) != len(cycle_edges):
            raise AssertionError(f"invalid fundamental cycle for chord {edge}")
        cycles.append({
            "chord": list(edge),
            "vertices": vertices_on_path + [a],
            "edges": [list(x) for x in cycle_edges],
            "length": len(cycle_edges),
        })

    edge_index = {edge: i for i, edge in enumerate(edges)}
    incidence = []
    for cycle in cycles:
        row = [0] * len(edges)
        for edge in cycle["edges"]:
            row[edge_index[tuple(edge)]] ^= 1
        incidence.append(row)
    rank = _gf2_rank(incidence)
    expected_rank = len(edges) - len(vertices) + 1
    if len(cycles) != expected_rank or rank != expected_rank:
        raise AssertionError(
            f"fundamental cycle basis mismatch: cycles={len(cycles)}, "
            f"rank={rank}, expected={expected_rank}"
        )

    return {
        "vertices": len(vertices),
        "edges": len(edges),
        "spanning_tree_edges": len(tree_edges),
        "fundamental_cycle_count": len(cycles),
        "cycle_space_dimension": expected_rank,
        "gf2_incidence_rank": rank,
        "basis_verified": True,
        "cycles": cycles,
        "scope": (
            "A deterministic fundamental cycle basis of the finite undirected "
            "maximal-tree exchange graph. The GF(2) incidence rank certifies the "
            "cycle-space basis combinatorially; it makes no assertion about "
            "relations among Nielsen automorphisms or topological mapping classes."
        ),
    }


if __name__ == "__main__":
    print(verify())
