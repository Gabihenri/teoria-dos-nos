#!/usr/bin/env python3
"""Profile components with positive local MI across D8 x holonomy cells."""
from __future__ import annotations
import argparse, json, math
from pathlib import Path

def mutual_information(m):
    total = sum(map(sum, m))
    if total == 0: return 0.0
    rows = [sum(r) for r in m]
    cols = [sum(m[w][h] for w in range(30)) for h in range(2)]
    out = 0.0
    for w in range(30):
        for h in range(2):
            n = m[w][h]
            if n: out += n / total * math.log2(n * total / (rows[w] * cols[h]))
    return out

def d8_classes():
    def canonical(word):
        n, rev = len(word), word[::-1]
        return min([word[i:] + word[:i] for i in range(n)] +
                   [rev[i:] + rev[:i] for i in range(n)])
    return sorted({canonical(format(i, "08b")) for i in range(256)})

def analyze(data):
    components = data.get("joint_by_component_decompositions")
    if not isinstance(components, list) or len(components) != data.get("components_with_paths"):
        raise ValueError("component census count mismatch")
    global_m = [[int(x) for x in row] for row in data["joint_global_30x2_decompositions"]]
    if len(global_m) != 30 or any(len(row) != 2 for row in global_m):
        raise ValueError("global matrix must be 30x2")
    aggregate = [[0, 0] for _ in range(30)]
    positive = [[0, 0] for _ in range(30)]
    complement = [[0, 0] for _ in range(30)]
    roots, positive_records = set(), []
    positive_count = nonempty_count = 0
    for item in components:
        root = item.get("component_root")
        if type(root) is not int or root < 0 or root in roots:
            raise ValueError("invalid or duplicate component root")
        roots.add(root)
        m, seen = [[0, 0] for _ in range(30)], set()
        for cell in item.get("cells", []):
            if not isinstance(cell, list) or len(cell) != 2: raise ValueError("malformed sparse cell")
            idx, raw = cell
            if type(idx) is not int or not 0 <= idx < 60 or idx in seen:
                raise ValueError("invalid or duplicate cell index")
            seen.add(idx)
            count = int(raw)
            if count <= 0: raise ValueError("sparse counts must be positive")
            m[idx // 2][idx % 2] = count
        c8 = item.get("C8_total")
        if type(c8) is not int or sum(map(sum, m)) != 4 * c8:
            raise ValueError("local total does not reconcile to C8")
        if c8:
            nonempty_count += 1
            mi = mutual_information(m)
            if mi > 1e-15:
                positive_count += 1
                positive_records.append({"root": root, "C8_total": c8, "MI_bits": mi})
                target = positive
            else: target = complement
        else: target = complement
        for w in range(30):
            for h in range(2):
                aggregate[w][h] += m[w][h]
                target[w][h] += m[w][h]
    if aggregate != global_m: raise ValueError("component matrices fail exact global reconciliation")
    if positive_count == 0 or positive_count == nonempty_count:
        raise ValueError("profile requires positive and complement groups")
    words = d8_classes()
    hist = {x["canonical_word"]: int(x["cycles"]) * 4
            for x in data.get("provenance_word_dihedral_histogram", [])}
    for w, word in enumerate(words):
        if sum(global_m[w]) != hist.get(word, 0):
            raise ValueError("D8 row order/marginal does not match provenance histogram")
    if any(positive[w][h] + complement[w][h] != global_m[w][h]
           for w in range(30) for h in range(2)):
        raise ValueError("positive/complement split does not reconstruct global cells")
    total = lambda m: sum(map(sum, m))
    p_total, c_total, g_total = total(positive), total(complement), total(global_m)
    class_profile = []
    for w, word in enumerate(words):
        p_row, c_row, g_row = sum(positive[w]), sum(complement[w]), sum(global_m[w])
        p_rate = positive[w][0] / p_row if p_row else None
        c_rate = complement[w][0] / c_row if c_row else None
        class_profile.append({
            "index": w, "canonical_word": word,
            "positive_group_decompositions": p_row,
            "complement_group_decompositions": c_row,
            "global_decompositions": g_row,
            "positive_group_share_of_word": p_row / g_row if g_row else None,
            "positive_holonomy_14_fraction": p_rate,
            "complement_holonomy_14_fraction": c_rate,
            "delta_holonomy_14_fraction": p_rate - c_rate if p_rate is not None and c_rate is not None else None,
            "positive_cells": positive[w], "complement_cells": complement[w]})
    cells = []
    for w, word in enumerate(words):
        for h, label in enumerate(["{1,4}", "{2,3}"]):
            g, p = global_m[w][h], positive[w][h]
            cells.append({"canonical_word": word, "holonomy_class": label,
                          "positive_group_raw_decompositions": p,
                          "global_raw_decompositions": g,
                          "positive_group_share_of_cell": p / g if g else None})
    top = sorted(positive_records, key=lambda x: (-x["MI_bits"], -x["C8_total"], x["root"]))[:20]
    return {
        "status": "validated", "component_count": len(components),
        "components_with_positive_C8": nonempty_count,
        "components_with_positive_local_MI": positive_count,
        "positive_MI_threshold_bits": 1e-15,
        "positive_group_raw_decompositions": p_total,
        "complement_group_raw_decompositions": c_total,
        "global_raw_decompositions": g_total,
        "positive_group_fraction_of_global_decompositions": p_total / g_total,
        "MI_positive_group_bits": mutual_information(positive),
        "MI_complement_group_bits": mutual_information(complement),
        "MI_global_bits": mutual_information(global_m),
        "non_additivity_note": "Group MIs are separate nonlinear summaries; they do not sum to global MI.",
        "positive_MI_components_top20": top,
        "D8_class_profile": class_profile, "cell_profile_30x2": cells,
        "interpretation_limit": "Descriptive partition of this finite labelled matrix. Components are not IID; no p-values, causal interpretation, or topological invariance are claimed."}

def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("input", type=Path)
    parser.add_argument("--output", type=Path)
    args = parser.parse_args()
    result = json.dumps(analyze(json.loads(args.input.read_text())), indent=2, sort_keys=True) + "\n"
    if args.output:
        args.output.parent.mkdir(parents=True, exist_ok=True)
        args.output.write_text(result)
    else: print(result, end="")

if __name__ == "__main__": main()
