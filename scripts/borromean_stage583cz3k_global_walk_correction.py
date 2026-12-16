#!/usr/bin/env python3
"""Independent global audit of the length-three walk correction identity."""
import gzip
import json
import sys
from array import array
from collections import Counter

ROWS = 1_629_156
COLS = 791_676
VERTICES = ROWS + COLS
EXPECTED_EDGES = 2_984_225
EXPECTED_SIMPLE_PATHS = 188_735_227


def find(parent, x):
    while parent[x] != x:
        parent[x] = parent[parent[x]]
        x = parent[x]
    return x


def main(source):
    parent = array("i", range(VERTICES))
    size = array("i", [1]) * VERTICES
    row_degree = array("i", [0]) * ROWS
    col_neighbors = [[] for _ in range(COLS)]
    edges = 0

    with gzip.open(source, "rt", encoding="utf-8") as stream:
        for expected_row, line in enumerate(stream):
            item = json.loads(line)
            row = item["row_id"]
            if row != expected_row:
                raise ValueError("row_id sequence is not contiguous")
            for column, coefficient in item["coefficients"]:
                if not 1 <= coefficient <= 4:
                    raise ValueError("coefficient is not a nonzero F5 element")
                if not 0 <= column < COLS:
                    raise ValueError("column index out of range")
                row_degree[row] += 1
                col_neighbors[column].append(row)
                a, b = find(parent, row), find(parent, ROWS + column)
                if a != b:
                    if size[a] < size[b]:
                        a, b = b, a
                    parent[b] = a
                    size[a] += size[b]
                edges += 1

    if edges != EXPECTED_EDGES:
        raise ValueError(f"expected {EXPECTED_EDGES} edges, got {edges}")
    col_degree = array("i", (len(ns) for ns in col_neighbors))
    component_vertices = Counter()
    for vertex in range(VERTICES):
        component_vertices[find(parent, vertex)] += 1

    walks_by_component = Counter()
    correction_by_component = Counter()
    edges_by_component = Counter()

    # For each middle column x, count all walks r-x-y-c:
    # deg(x) * sum_{y in N(x)} deg(y).
    for column, rows in enumerate(col_neighbors):
        if not rows:
            continue
        root = find(parent, ROWS + column)
        degree_sum = sum(row_degree[y] for y in rows)
        walks_by_component[root] += len(rows) * degree_sum
        for row in rows:
            correction_by_component[root] += row_degree[row] + len(rows) - 1
            edges_by_component[root] += 1

    all_roots = set(walks_by_component) | set(correction_by_component)
    component_results = []
    total_walks = total_correction = total_simple = 0
    for root in all_roots:
        walks = walks_by_component[root]
        correction = correction_by_component[root]
        simple = walks - correction
        if simple < 0:
            raise AssertionError("negative corrected path count")
        total_walks += walks
        total_correction += correction
        total_simple += simple
        component_results.append({
            "vertices": component_vertices[root],
            "edges": edges_by_component[root],
            "length3_walks": walks,
            "repeated_endpoint_walks_removed": correction,
            "simple_length3_paths": simple,
        })

    component_results.sort(key=lambda x: x["simple_length3_paths"], reverse=True)
    if total_simple != EXPECTED_SIMPLE_PATHS:
        raise AssertionError(
            f"expected {EXPECTED_SIMPLE_PATHS} simple paths, got {total_simple}"
        )

    result = {
        "stage": "583-CZ.3-K-global-walk-correction-audit",
        "status": "passed",
        "rows": ROWS,
        "columns": COLS,
        "edges": edges,
        "components_including_isolates": len(component_vertices),
        "nonisolated_components": len(all_roots),
        "total_length3_walks": total_walks,
        "repeated_endpoint_walks_removed": total_correction,
        "simple_length3_paths": total_simple,
        "largest_four_components": component_results[:4],
        "identity": "sum_x deg(x)*sum_{y in N(x)}deg(y) - sum_(r,c in E)(deg(r)+deg(c)-1)",
        "audit": "Exact component-wise aggregation over the original sparse incidence list; no dense matrix or per-pair product materialized.",
        "scope": "Global scalar path count and component profile only; does not compute endpoint multiplicities, internal-disjoint path pairs, or C8.",
    }
    print(json.dumps(result, sort_keys=True))


if __name__ == "__main__":
    if len(sys.argv) != 2:
        raise SystemExit("usage: global_walk_correction_audit.py SOURCE.jsonl.gz")
    main(sys.argv[1])
