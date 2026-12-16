#!/usr/bin/env python3
"""Exact descriptive analysis of the AH.6 word-by-holonomy census."""
from __future__ import annotations
import argparse
import json
import math
from pathlib import Path


def canonical_d8_raw(word: int) -> int:
    best = 255
    for rev in (False, True):
        value = word
        if rev:
            value = sum(((word >> i) & 1) << (7 - i) for i in range(8))
        for shift in range(8):
            rotated = ((value >> shift) | (value << (8 - shift))) & 255
            best = min(best, rotated)
    return best


def dense_d8(word: int) -> int:
    best = canonical_d8_raw(word)
    return sum(canonical_d8_raw(x) == x for x in range(best))


def entropy(probabilities: list[float]) -> float:
    return -sum(p * math.log2(p) for p in probabilities if p > 0.0)


def analyze_matrix(matrix: list[list[int]]) -> dict:
    if len(matrix) != 30 or any(len(row) != 2 for row in matrix):
        raise ValueError("matrix must be exactly 30x2")
    if any(type(x) is not int or x < 0 for row in matrix for x in row):
        raise ValueError("matrix cells must be nonnegative integers")
    total = sum(map(sum, matrix))
    if total <= 0:
        raise ValueError("matrix total must be positive")
    rows = [sum(row) for row in matrix]
    cols = [sum(matrix[w][h] for w in range(30)) for h in range(2)]
    joint = [[x / total for x in row] for row in matrix]
    pw = [x / total for x in rows]
    ph = [x / total for x in cols]
    h_w, h_h = entropy(pw), entropy(ph)
    h_joint = entropy([x for row in joint for x in row])
    mi = sum(
        joint[w][h] * math.log2(joint[w][h] / (pw[w] * ph[h]))
        for w in range(30) for h in range(2) if joint[w][h] > 0.0
    )
    conditional_h_given_w = [
        ([matrix[w][h] / rows[w] for h in range(2)] if rows[w] else None)
        for w in range(30)
    ]
    conditional_w_given_h = [
        ([matrix[w][h] / cols[h] for w in range(30)] if cols[h] else None)
        for h in range(2)
    ]
    return {
        "total": total,
        "row_totals": rows,
        "column_totals": cols,
        "p_word": pw,
        "p_holonomy": ph,
        "p_holonomy_given_word": conditional_h_given_w,
        "p_word_given_holonomy": conditional_w_given_h,
        "entropy_word_bits": h_w,
        "entropy_holonomy_bits": h_h,
        "entropy_joint_bits": h_joint,
        "mutual_information_bits": mi,
        "mutual_information_normalized_by_min_entropy": (
            mi / min(h_w, h_h) if min(h_w, h_h) > 0 else None
        ),
    }



def analyze_component_matrices(
    component_matrices: list[list[list[int]]], global_matrix: list[list[int]]
) -> dict:
    """Analyze component-level dependence and exact leave-one-component-out MI."""
    analyze_matrix(global_matrix)  # validates shape, type, and positive total
    if not component_matrices:
        raise ValueError("component matrices must not be empty")
    aggregate = [[0, 0] for _ in range(30)]
    component_mi = []
    loo_mi = []
    positive_components = 0
    ranked_components = []
    for matrix in component_matrices:
        if len(matrix) != 30 or any(len(row) != 2 for row in matrix):
            raise ValueError("each component matrix must be exactly 30x2")
        if any(type(x) is not int or x < 0 for row in matrix for x in row):
            raise ValueError("component cells must be nonnegative integers")
        total = sum(map(sum, matrix))
        for w in range(30):
            for h in range(2):
                aggregate[w][h] += matrix[w][h]
        if total:
            positive_components += 1
            component_mi.append(analyze_matrix(matrix)["mutual_information_bits"])
            remaining = [
                [global_matrix[w][h] - matrix[w][h] for h in range(2)]
                for w in range(30)
            ]
            if any(x < 0 for row in remaining for x in row):
                raise ValueError("component cell exceeds global cell")
            if sum(map(sum, remaining)) > 0:
                loo_mi.append(analyze_matrix(remaining)["mutual_information_bits"])
        else:
            remaining = global_matrix
        ranked_components.append((total, matrix))
    if aggregate != global_matrix:
        raise ValueError("component matrices do not sum exactly to global matrix")

    def summary(values: list[float]) -> dict | None:
        if not values:
            return None
        ordered = sorted(values)
        n = len(ordered)
        def quantile(p: float) -> float:
            if n == 1:
                return ordered[0]
            position = (n - 1) * p
            lo, hi = math.floor(position), math.ceil(position)
            return ordered[lo] + (ordered[hi] - ordered[lo]) * (position - lo)
        return {
            "count": n,
            "min_bits": ordered[0],
            "q10_bits": quantile(0.10),
            "q25_bits": quantile(0.25),
            "median_bits": quantile(0.50),
            "q75_bits": quantile(0.75),
            "q90_bits": quantile(0.90),
            "mean_bits": sum(ordered) / n,
            "max_bits": ordered[-1],
        }

    ranked_components.sort(key=lambda item: item[0], reverse=True)
    leave_top_k = {}
    for k in (1, 4, 10):
        removed = ranked_components[:k]
        remaining = [
            [
                global_matrix[w][h] - sum(matrix[w][h] for _, matrix in removed)
                for h in range(2)
            ]
            for w in range(30)
        ]
        if any(x < 0 for row in remaining for x in row):
            raise ValueError(f"top-{k} component removal exceeds global cell")
        leave_top_k[str(k)] = (
            analyze_matrix(remaining)["mutual_information_bits"]
            if sum(map(sum, remaining)) > 0 else None
        )
    return {
        "component_count": len(component_matrices),
        "components_with_positive_C8": positive_components,
        "component_mutual_information_bits": summary(component_mi),
        "leave_one_component_out_global_mutual_information_bits": summary(loo_mi),
        "leave_top_k_components_out_global_mutual_information_bits": leave_top_k,
        "dependence_note": (
            "Component-level descriptive heterogeneity; components are not assumed IID."
        ),
    }


def parse_int_matrix(raw: list[list[str]]) -> list[list[int]]:
    return [[int(x) for x in row] for row in raw]


def validate_artifact(data: dict) -> list[list[int]]:
    raw = parse_int_matrix(data["joint_global_30x2_decompositions"])
    cycles = parse_int_matrix(data["joint_global_30x2_cycles"])
    if len(raw) != 30 or len(cycles) != 30:
        raise ValueError("AH.6 matrices must have 30 rows")
    for w in range(30):
        for h in range(2):
            if raw[w][h] % 4:
                raise ValueError(f"raw cell ({w},{h}) is not divisible by four")
            if raw[w][h] // 4 != cycles[w][h]:
                raise ValueError(f"raw/normalized mismatch at ({w},{h})")
    result = analyze_matrix(cycles)
    if result["total"] != 157435838818:
        raise ValueError("normalized total does not match AG")
    expected_cols = [int(data["C8_class_{1,4}"]), int(data["C8_class_{2,3}"])]
    if result["column_totals"] != expected_cols:
        raise ValueError("holonomy marginals do not match AG")
    word_hist = data["provenance_word_dihedral_histogram"]
    expected_rows = [0] * 30
    for item in word_hist:
        word = int(item["canonical_word"], 2)
        expected_rows[dense_d8(word)] += int(item["cycles"])
    if result["row_totals"] != expected_rows:
        raise ValueError("word marginals do not match AG")
    return cycles


def parse_component_sparse_matrices(
    data: dict, global_cycles: list[list[int]]
) -> tuple[list[list[list[int]]], list[dict]]:
    raw_components = data.get("joint_by_component_decompositions")
    if not isinstance(raw_components, list):
        raise ValueError("missing joint_by_component_decompositions")
    global_raw = [[4 * global_cycles[w][h] for h in range(2)] for w in range(30)]
    matrices = []
    metadata = []
    roots = set()
    aggregate = [[0, 0] for _ in range(30)]
    for item in raw_components:
        root = item.get("component_root")
        if type(root) is not int or root < 0 or root in roots:
            raise ValueError("invalid or duplicate component_root")
        roots.add(root)
        matrix = [[0, 0] for _ in range(30)]
        seen = set()
        for cell in item.get("cells", []):
            if not isinstance(cell, list) or len(cell) != 2:
                raise ValueError("sparse cell must be [flat_index, decimal_count]")
            index, raw_count = cell
            if type(index) is not int or not 0 <= index < 60 or index in seen:
                raise ValueError("invalid or duplicate sparse cell index")
            seen.add(index)
            count = int(raw_count)
            if count <= 0:
                raise ValueError("sparse cells must store positive counts only")
            matrix[index // 2][index % 2] = count
        raw_total = sum(map(sum, matrix))
        if raw_total % 4:
            raise ValueError(f"component {root} raw total is not divisible by four")
        c8_total = item.get("C8_total")
        if type(c8_total) is not int or raw_total // 4 != c8_total:
            raise ValueError(f"component {root} C8 total does not reconcile")
        for w in range(30):
            for h in range(2):
                aggregate[w][h] += matrix[w][h]
        matrices.append(matrix)
        metadata.append({"component_root": root, "C8_total": c8_total})
    if aggregate != global_raw:
        raise ValueError("sparse component matrices do not sum exactly to global raw matrix")
    return matrices, metadata


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("input", type=Path)
    parser.add_argument("--output", type=Path)
    args = parser.parse_args()
    data = json.loads(args.input.read_text())
    matrix = validate_artifact(data)
    report = analyze_matrix(matrix)
    report["source_stage"] = data.get("stage")
    report["source_counts"] = {
        key: data.get(key)
        for key in (
            "components_with_paths",
            "candidate_endpoint_pair_joins",
            "direct_oracle_checks",
            "AH_real_join_checks",
            "AH_direct_30x2_checks",
        )
        if key in data
    }
    report["occupied_word_classes"] = sum(total > 0 for total in report["row_totals"])
    if "joint_by_component_decompositions" in data:
        component_matrices, component_metadata = parse_component_sparse_matrices(data, matrix)
        global_raw = [[4 * matrix[w][h] for h in range(2)] for w in range(30)]
        report["component_analysis"] = analyze_component_matrices(
            component_matrices, global_raw
        )
        report["component_analysis"]["status"] = "validated"
        report["component_analysis"]["component_metadata_count"] = len(component_metadata)
        report["component_analysis"]["component_total_checks"] = "all component raw totals / 4 equal recorded C8_total"
        report["component_analysis"]["matrix_reconciliation"] = "all 60 cells sum exactly to global raw decomposition matrix"
    else:
        report["component_analysis"] = {
            "status": "not_available",
            "reason": "AH.6 artifact does not yet include component-level 30x2 matrices.",
        }
    report["validation"] = "passed"
    report["interpretation_scope"] = (
        "Finite census of the supplied labelled matrix; L/R provenance words "
        "are presentation-dependent and no topological invariance or causality is implied."
    )
    rendered = json.dumps(report, indent=2, sort_keys=True) + "\n"
    if args.output:
        args.output.write_text(rendered)
    else:
        print(rendered, end="")


if __name__ == "__main__":
    main()
