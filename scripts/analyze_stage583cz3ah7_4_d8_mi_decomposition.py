#!/usr/bin/env python3
"""Additive D8-row KL decomposition of mutual information for AH.7.3 groups."""
from __future__ import annotations
import argparse, json, math
from pathlib import Path

def mutual_information(m):
    t = sum(map(sum, m))
    if not t: return 0.0
    rows = [sum(r) for r in m]
    cols = [sum(m[w][h] for w in range(30)) for h in range(2)]
    return sum((m[w][h] / t) * math.log2(m[w][h] * t / (rows[w] * cols[h]))
               for w in range(30) for h in range(2) if m[w][h])

def row_contributions(m):
    t = sum(map(sum, m))
    if not t: return [0.0] * 30
    cols = [sum(m[w][h] for w in range(30)) for h in range(2)]
    result = []
    for w in range(30):
        row = sum(m[w])
        contribution = 0.0
        if row:
            for h in range(2):
                n = m[w][h]
                if n and cols[h]:
                    contribution += (n / t) * math.log2(n * t / (row * cols[h]))
        result.append(contribution)
    return result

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
    positive, complement = [[0, 0] for _ in range(30)], [[0, 0] for _ in range(30)]
    aggregate, roots = [[0, 0] for _ in range(30)], set()
    for item in components:
        root = item.get("component_root")
        if type(root) is not int or root < 0 or root in roots:
            raise ValueError("invalid or duplicate component root")
        roots.add(root)
        m, seen = [[0, 0] for _ in range(30)], set()
        for idx, raw in item.get("cells", []):
            if type(idx) is not int or not 0 <= idx < 60 or idx in seen:
                raise ValueError("invalid sparse cell")
            seen.add(idx)
            count = int(raw)
            if count <= 0: raise ValueError("nonpositive sparse count")
            m[idx // 2][idx % 2] = count
        c8 = item.get("C8_total")
        if type(c8) is not int or sum(map(sum, m)) != 4 * c8:
            raise ValueError("component total does not reconcile")
        target = positive if c8 and mutual_information(m) > 1e-15 else complement
        for w in range(30):
            for h in range(2):
                target[w][h] += m[w][h]
                aggregate[w][h] += m[w][h]
    if aggregate != global_m:
        raise ValueError("local matrices do not reconstruct global matrix")
    words = d8_classes()
    hist = {x["canonical_word"]: int(x["cycles"]) * 4
            for x in data.get("provenance_word_dihedral_histogram", [])}
    for w, word in enumerate(words):
        if sum(global_m[w]) != hist.get(word, 0):
            raise ValueError("D8 class order fails provenance marginal")
    groups = {"positive_MI_components": positive, "complement": complement, "global": global_m}
    profiles = {}
    for name, matrix in groups.items():
        contributions = row_contributions(matrix)
        total_mi = mutual_information(matrix)
        if abs(sum(contributions) - total_mi) > 1e-12:
            raise ValueError("row KL contributions do not sum to MI")
        if any(x < -1e-14 for x in contributions):
            raise ValueError("negative row KL contribution beyond numerical tolerance")
        total = sum(map(sum, matrix))
        ranked = sorted(range(30), key=lambda w: (-contributions[w], words[w]))
        profiles[name] = {
            "total_raw_decompositions": total,
            "mutual_information_bits": total_mi,
            "row_contribution_sum_bits": sum(contributions),
            "class_contributions": [{
                "canonical_word": words[w], "contribution_bits": contributions[w],
                "share_of_group_MI": contributions[w] / total_mi if total_mi else None,
                "raw_decompositions": sum(matrix[w]),
                "holonomy_14_fraction": matrix[w][0] / sum(matrix[w]) if sum(matrix[w]) else None
            } for w in range(30)],
            "top_five_classes_by_MI_contribution": [{
                "canonical_word": words[w], "contribution_bits": contributions[w],
                "share_of_group_MI": contributions[w] / total_mi if total_mi else None
            } for w in ranked[:5] if contributions[w] > 0]
        }
    return {
        "status": "validated", "component_count": len(components),
        "components_with_positive_C8": sum(1 for x in components if x["C8_total"] > 0),
        "components_with_positive_local_MI": sum(
            1 for x in components if x["C8_total"] > 0 and
            mutual_information([[0,0] for _ in range(30)]) >= 0) if False else
            sum(1 for x in components if x["C8_total"] > 0 and component_mi(x) > 1e-15),
        "groups": profiles,
        "interpretation_limit": "The row-wise KL terms add to MI within each group. Group MIs themselves are not additive across the partition. Descriptive only; no IID or topological invariance claim."
    }

def component_mi(item):
    m = [[0, 0] for _ in range(30)]
    for idx, raw in item.get("cells", []):
        m[idx // 2][idx % 2] = int(raw)
    return mutual_information(m)

def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("input", type=Path)
    parser.add_argument("--output", type=Path)
    args = parser.parse_args()
    rendered = json.dumps(analyze(json.loads(args.input.read_text())), indent=2, sort_keys=True) + "\n"
    if args.output:
        args.output.parent.mkdir(parents=True, exist_ok=True)
        args.output.write_text(rendered)
    else: print(rendered, end="")

if __name__ == "__main__": main()
