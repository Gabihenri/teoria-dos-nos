#!/usr/bin/env python3
"""Descriptive size/heterogeneity analysis for the validated AH.7.1 census.

No IID or inferential interpretation is attached to component-level correlations.
"""
from __future__ import annotations
import argparse
import json
import math
from pathlib import Path


def mutual_information(matrix: list[list[int]]) -> float:
    total = sum(map(sum, matrix))
    if total <= 0:
        return 0.0
    rows = [sum(row) for row in matrix]
    cols = [sum(matrix[w][h] for w in range(30)) for h in range(2)]
    result = 0.0
    for w in range(30):
        for h in range(2):
            value = matrix[w][h]
            if value:
                result += (value / total) * math.log2(
                    value * total / (rows[w] * cols[h])
                )
    return result


def average_ranks(values: list[float]) -> list[float]:
    order = sorted(range(len(values)), key=lambda i: values[i])
    ranks = [0.0] * len(values)
    i = 0
    while i < len(order):
        j = i + 1
        while j < len(order) and values[order[j]] == values[order[i]]:
            j += 1
        rank = ((i + 1) + j) / 2.0
        for k in range(i, j):
            ranks[order[k]] = rank
        i = j
    return ranks


def correlation(x: list[float], y: list[float]) -> float | None:
    if len(x) != len(y) or len(x) < 2:
        return None
    mx, my = sum(x) / len(x), sum(y) / len(y)
    dx, dy = [v - mx for v in x], [v - my for v in y]
    denom = math.sqrt(sum(v * v for v in dx) * sum(v * v for v in dy))
    return sum(a * b for a, b in zip(dx, dy)) / denom if denom else None


def analyze(data: dict) -> dict:
    components = data.get("joint_by_component_decompositions")
    if not isinstance(components, list) or not components:
        raise ValueError("missing component-level joint census")
    global_raw = [[int(x) for x in row] for row in data["joint_global_30x2_decompositions"]]
    if len(global_raw) != 30 or any(len(row) != 2 for row in global_raw):
        raise ValueError("global matrix must be 30x2")

    aggregate = [[0, 0] for _ in range(30)]
    records = []
    roots = set()
    for item in components:
        root = item.get("component_root")
        if type(root) is not int or root < 0 or root in roots:
            raise ValueError("invalid or duplicate component root")
        roots.add(root)
        matrix = [[0, 0] for _ in range(30)]
        seen = set()
        for cell in item.get("cells", []):
            if not isinstance(cell, list) or len(cell) != 2:
                raise ValueError("sparse cell must have two fields")
            index, raw_count = cell
            if type(index) is not int or not 0 <= index < 60 or index in seen:
                raise ValueError("invalid or duplicate sparse cell index")
            seen.add(index)
            count = int(raw_count)
            if count <= 0:
                raise ValueError("sparse counts must be positive")
            matrix[index // 2][index % 2] = count
        raw_total = sum(map(sum, matrix))
        c8 = item.get("C8_total")
        if type(c8) is not int or raw_total != 4 * c8:
            raise ValueError("component raw total does not reconcile to C8")
        for w in range(30):
            for h in range(2):
                aggregate[w][h] += matrix[w][h]
        if c8:
            records.append({
                "root": root,
                "C8_total": c8,
                "MI_bits": mutual_information(matrix),
            })
    if aggregate != global_raw:
        raise ValueError("component matrices do not sum exactly to global raw matrix")
    if len(components) != data.get("components_with_paths"):
        raise ValueError("component count does not match census header")

    positive_mi = [r for r in records if r["MI_bits"] > 1e-15]
    ordered = sorted(records, key=lambda r: (r["C8_total"], r["root"]))
    quartiles = []
    n = len(ordered)
    for q in range(4):
        group = ordered[q * n // 4:(q + 1) * n // 4]
        quartiles.append({
            "quartile_by_C8_rank": q + 1,
            "component_count": len(group),
            "min_C8": group[0]["C8_total"],
            "max_C8": group[-1]["C8_total"],
            "positive_local_MI_count": sum(r["MI_bits"] > 1e-15 for r in group),
            "mean_local_MI_bits": sum(r["MI_bits"] for r in group) / len(group),
        })

    x = [math.log10(r["C8_total"]) for r in records]
    y = [r["MI_bits"] for r in records]
    rho = correlation(average_ranks([float(r["C8_total"]) for r in records]), average_ranks(y))
    top_by_size = sorted(records, key=lambda r: r["C8_total"], reverse=True)
    total_c8 = sum(r["C8_total"] for r in records)
    top_size = [{
        "root": r["root"],
        "C8_total": r["C8_total"],
        "local_MI_bits": r["MI_bits"],
        "share_of_total_C8": r["C8_total"] / total_c8,
    } for r in top_by_size[:4]]
    top_mi = sorted(records, key=lambda r: r["MI_bits"], reverse=True)[:4]

    return {
        "status": "validated",
        "component_count": len(components),
        "components_with_positive_C8": len(records),
        "components_with_positive_local_MI": len(positive_mi),
        "fraction_positive_local_MI": len(positive_mi) / len(records),
        "local_MI_max_bits": max(r["MI_bits"] for r in records),
        "local_MI_mean_bits": sum(r["MI_bits"] for r in records) / len(records),
        "local_MI_median_bits": sorted(r["MI_bits"] for r in records)[len(records) // 2],
        "pearson_log10_C8_vs_local_MI": correlation(x, y),
        "spearman_C8_vs_local_MI": rho,
        "size_quartiles": quartiles,
        "largest_four_components": top_size,
        "highest_four_local_MI_components": [{
            "root": r["root"], "C8_total": r["C8_total"], "local_MI_bits": r["MI_bits"]
        } for r in top_mi],
        "top_component_C8_shares": {
            str(k): sum(r["C8_total"] for r in top_by_size[:k]) / total_c8
            for k in (1, 4, 10, 100)
        },
        "interpretation_limit": (
            "Descriptive analysis of this finite labelled matrix only. "
            "Components are not assumed IID; no p-values or topological invariance are claimed."
        ),
    }


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("input", type=Path)
    parser.add_argument("--output", type=Path)
    args = parser.parse_args()
    report = analyze(json.loads(args.input.read_text()))
    rendered = json.dumps(report, indent=2, sort_keys=True) + "\n"
    if args.output:
        args.output.write_text(rendered)
    else:
        print(rendered, end="")


if __name__ == "__main__":
    main()
