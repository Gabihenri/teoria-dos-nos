#!/usr/bin/env python3
"""Exact upper bound on the endpoint-pair join work for 8-cycle counting."""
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


def rows(source):
    with gzip.open(source, "rt", encoding="utf-8") as stream:
        for expected, line in enumerate(stream):
            item = json.loads(line)
            if item["row_id"] != expected:
                raise ValueError("row_id sequence is not contiguous")
            yield item["row_id"], item["coefficients"]


def main(source):
    parent = array("i", range(VERTICES))
    size = array("i", [1]) * VERTICES
    rd = array("i", [0]) * ROWS
    cd = array("i", [0]) * COLS
    edge_count = 0

    # Pass 1: degrees and connected components.
    for row, coefficients in rows(source):
        for col, _ in coefficients:
            rd[row] += 1
            cd[col] += 1
            a, b = find(parent, row), find(parent, ROWS + col)
            if a != b:
                if size[a] < size[b]:
                    a, b = b, a
                parent[b] = a
                size[a] += size[b]
            edge_count += 1
    if edge_count != EXPECTED_EDGES:
        raise ValueError(f"wrong edge count: {edge_count}")

    # Pass 2: sum of opposite-side degrees in each open neighborhood.
    row_sum = array("q", [0]) * ROWS
    col_sum = array("q", [0]) * COLS
    for row, coefficients in rows(source):
        for col, _ in coefficients:
            row_sum[row] += cd[col]
            col_sum[col] += rd[row]

    # Pass 3: sum deg(c1)*deg(r1) over every simple 3-path c1-rA-cB-r1.
    total = 0
    by_component = Counter()
    paths3 = 0
    for row, coefficients in rows(source):
        root = find(parent, row)
        for col, _ in coefficients:
            left = row_sum[row] - cd[col]
            right = col_sum[col] - rd[row]
            paths3 += (rd[row] - 1) * (cd[col] - 1)
            total += left * right
            by_component[root] += left * right

    largest = sorted(by_component, key=by_component.get, reverse=True)[:4]
    result = {
        "stage": "583-CZ.3-D-path3-endpoint-join-work",
        "status": "passed",
        "rows": ROWS,
        "columns": COLS,
        "edges": edge_count,
        "simple_length3_paths": paths3,
        "endpoint_join_candidates_before_path_lookup_and_disjointness": total,
        "largest_four_component_candidate_work": [
            {"candidate_pairs": by_component[root]} for root in largest
        ],
        "interpretation": "For each 3-path with endpoints c1,r1, count all endpoint pairs c2 in N(r1), r2 in N(c1). This is an exact upper bound on raw joins before checking whether c2-r2 has a 3-path and before vertex-disjointness.",
        "formula": "sum_(r,c in E) (sum_(x in N(r)\\{c}) deg(x)) * (sum_(y in N(c)\\{r}) deg(y))",
        "audit": "Three passes over the hashed 583-CC source; DSU components and degrees are computed in pass 1, neighborhood degree sums in pass 2, exact candidate work in pass 3."
    }
    print(json.dumps(result, sort_keys=True))


if __name__ == "__main__":
    if len(sys.argv) != 2:
        raise SystemExit("usage: path3_endpoint_join_work.py SOURCE.jsonl.gz")
    main(sys.argv[1])
