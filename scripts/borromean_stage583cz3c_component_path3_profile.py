#!/usr/bin/env python3
"""Exact component and length-3-path profile of the 583-CC incidence graph."""
import gzip
import json
import sys
from array import array
from collections import Counter

ROWS = 1_629_156
COLS = 791_676
VERTICES = ROWS + COLS
EXPECTED_EDGES = 2_984_225


def find(parent, x):
    while parent[x] != x:
        parent[x] = parent[parent[x]]
        x = parent[x]
    return x


def main(source):
    parent = array("i", range(VERTICES))
    size = array("i", [1]) * VERTICES
    row_degree = array("i", [0]) * ROWS
    col_degree = array("i", [0]) * COLS
    edge_count = 0
    with gzip.open(source, "rt", encoding="utf-8") as stream:
        for expected_row, line in enumerate(stream):
            item = json.loads(line)
            row = item["row_id"]
            if row != expected_row:
                raise ValueError("row_id sequence is not contiguous")
            for column, _coefficient in item["coefficients"]:
                if not 0 <= column < COLS:
                    raise ValueError("column index out of range")
                row_degree[row] += 1
                col_degree[column] += 1
                a = find(parent, row)
                b = find(parent, ROWS + column)
                if a != b:
                    if size[a] < size[b]:
                        a, b = b, a
                    parent[b] = a
                    size[a] += size[b]
                edge_count += 1
    if edge_count != EXPECTED_EDGES:
        raise ValueError(f"expected {EXPECTED_EDGES} edges, got {edge_count}")

    component_vertices = Counter()
    for vertex in range(VERTICES):
        component_vertices[find(parent, vertex)] += 1

    component_edges = Counter()
    component_length3_paths = Counter()
    length3_paths = 0
    with gzip.open(source, "rt", encoding="utf-8") as stream:
        for line in stream:
            item = json.loads(line)
            row = item["row_id"]
            root = find(parent, row)
            for column, _coefficient in item["coefficients"]:
                component_edges[root] += 1
                contribution = (row_degree[row] - 1) * (col_degree[column] - 1)
                component_length3_paths[root] += contribution
                length3_paths += contribution

    isolated = sum(1 for vertex, count in component_vertices.items()
                   if count == 1 and component_edges[vertex] == 0)
    nonisolated_components = sum(1 for vertex, count in component_vertices.items()
                                 if component_edges[vertex] > 0)
    largest_roots = sorted(component_edges, key=lambda root: component_edges[root],
                           reverse=True)[:4]
    largest = [{
        "vertices": component_vertices[root],
        "edges": component_edges[root],
        "simple_length3_paths": component_length3_paths[root],
    } for root in largest_roots]

    result = {
        "stage": "583-CZ.3-C-component-path3-profile",
        "status": "passed",
        "rows": ROWS,
        "columns": COLS,
        "edges": edge_count,
        "components_including_isolates": len(component_vertices),
        "isolated_vertices": isolated,
        "nonisolated_components": nonisolated_components,
        "largest_four_components": largest,
        "simple_length3_paths_total": length3_paths,
        "simple_length3_paths_interpretation": "Each undirected 3-edge path is counted once, from its column-side endpoint to its row-side endpoint, by its unique middle edge.",
        "degree_max_row": max(row_degree),
        "degree_max_column": max(col_degree),
        "audit": "Two-pass exact count; first pass constructs DSU and degrees, second pass sums (deg(row)-1)*(deg(column)-1) per edge.",
    }
    print(json.dumps(result, sort_keys=True))


if __name__ == "__main__":
    if len(sys.argv) != 2:
        raise SystemExit("usage: component_path3_profile.py SOURCE.jsonl.gz")
    main(sys.argv[1])
