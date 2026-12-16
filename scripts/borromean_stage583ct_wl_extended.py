#!/usr/bin/env python3
"""Stage 583-CT: extended coefficient-labelled 1-WL refinement of coefficient-labelled bipartite 1-WL."""
import argparse, gzip, hashlib, io, json, time
from pathlib import Path
from collections import Counter
import numpy as np
from scipy.sparse import csr_matrix
from scipy.sparse.csgraph import connected_components

def canonical_colors(signatures):
    palette = sorted(set(signatures))
    lut = {signature: color for color, signature in enumerate(palette)}
    return np.fromiter((lut[s] for s in signatures), dtype=np.int64, count=len(signatures))

def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--equations", type=Path, required=True)
    parser.add_argument("--output-dir", type=Path, required=True)
    parser.add_argument("--max-rounds", type=int, default=32)
    args = parser.parse_args()
    if args.max_rounds < 1:
        raise ValueError("--max-rounds must be positive")

    manifest_path = args.equations.with_name(args.equations.name.replace(".jsonl.gz", ".manifest.json"))
    manifest = json.loads(manifest_path.read_text())
    compressed = args.equations.read_bytes()
    if hashlib.sha256(compressed).hexdigest() != manifest["compressed_jsonl_sha256"]:
        raise ValueError("compressed equations SHA-256 mismatch")

    m, n = manifest["scalar_rows"], manifest["global_shared_columns"]
    nnz = manifest["coefficient_nonzeros"]
    row_idx = np.empty(nnz, dtype=np.int32)
    col_idx = np.empty(nnz, dtype=np.int32)
    values = np.empty(nnz, dtype=np.int8)
    pos = 0
    rows_seen = 0
    with gzip.GzipFile(fileobj=io.BytesIO(compressed)) as stream:
        for rows_seen, line in enumerate(stream, 1):
            obj = json.loads(line)
            for col, value in obj["coefficients"]:
                row_idx[pos] = rows_seen - 1
                col_idx[pos] = col
                values[pos] = value % 5
                pos += 1
    if rows_seen != m or pos != nnz:
        raise ValueError(f"input cardinality mismatch: rows={rows_seen}/{m}, nnz={pos}/{nnz}")

    left = row_idx.astype(np.int64)
    right = m + col_idx.astype(np.int64)
    rr = np.concatenate((left, right))
    cc = np.concatenate((right, left))
    dd = np.concatenate((values, values))
    adjacency = csr_matrix((dd, (rr, cc)), shape=(m+n, m+n), dtype=np.int8)
    adjacency.sum_duplicates()
    adjacency.sort_indices()
    if adjacency.nnz != 2 * nnz:
        raise ValueError("unexpected adjacency cardinality")

    component_count, component_labels = connected_components(adjacency, directed=False, return_labels=True)
    degree = np.diff(adjacency.indptr).astype(np.int32)
    initial = [(0 if i < m else 1, int(degree[i])) for i in range(m+n)]
    colors = canonical_colors(initial)
    history = []
    started = time.time()

    for round_number in range(1, args.max_rounds + 1):
        signatures = []
        for vertex in range(m+n):
            lo, hi = adjacency.indptr[vertex], adjacency.indptr[vertex+1]
            neighborhood = tuple(sorted(
                (int(adjacency.data[k]) % 5, int(colors[adjacency.indices[k]]))
                for k in range(lo, hi)
            ))
            signatures.append((int(vertex >= m), int(colors[vertex]), neighborhood))
        new_colors = canonical_colors(signatures)

        old_class_count = int(colors.max()) + 1
        new_class_count = int(new_colors.max()) + 1
        old_sizes = np.bincount(colors, minlength=old_class_count)
        # Encode each (old color, new color) pair in one int64. Since refinement
        # includes the old color, no old class can merge; unchanged class count
        # therefore means the partition itself has stabilized, regardless of
        # arbitrary renumbering of canonical color IDs.
        pair_codes = np.unique(colors * np.int64(new_class_count) + new_colors)
        subcolors_per_old = np.bincount(pair_codes // new_class_count, minlength=old_class_count)
        split_old = subcolors_per_old > 1
        split_class_count = int(np.count_nonzero(split_old))
        vertices_in_split_classes = int(old_sizes[split_old].sum())
        history.append({
            "round": round_number,
            "color_classes": new_class_count,
            "old_classes_split": split_class_count,
            "vertices_in_split_old_classes": vertices_in_split_classes
        })
        colors = new_colors
        if new_class_count == old_class_count:
            stabilized = True
            break
    else:
        stabilized = False

    # Build component fingerprints in one grouped pass. Each fingerprint is a
    # color histogram separated by the row/column side of each vertex.
    node_ids = np.arange(m+n, dtype=np.int64)
    sides = (node_ids >= m).astype(np.int8)
    order = np.lexsort((colors, sides, component_labels))
    ordered_comp = component_labels[order]
    ordered_side = sides[order]
    ordered_color = colors[order]
    triples = np.column_stack((ordered_comp, ordered_side, ordered_color))
    unique_triples, triple_counts = np.unique(triples, axis=0, return_counts=True)
    component_fingerprints = {}
    for (component, side, color), count in zip(unique_triples, triple_counts):
        component = int(component)
        if component not in component_fingerprints:
            component_fingerprints[component] = []
        component_fingerprints[component].append((int(side), int(color), int(count)))
    component_fingerprints = {
        component: tuple(entries)
        for component, entries in component_fingerprints.items()
        if sum(entry[2] for entry in entries) > 1
    }
    groups = Counter(component_fingerprints.values())
    repeated = []
    for fingerprint, count in groups.items():
        if count > 1:
            repeated.append({
                "component_count": count,
                "row_vertices": sum(v for side, color, v in fingerprint if side == 0),
                "column_vertices": sum(v for side, color, v in fingerprint if side == 1),
                "fingerprint_color_classes": len(fingerprint)
            })
    repeated.sort(key=lambda item: (-item["component_count"], item["row_vertices"] + item["column_vertices"]))

    result = {
        "stage": "583-CT-coefficient-labelled-1wl-refinement",
        "status": "passed",
        "field": "F5",
        "max_rounds": args.max_rounds,
        "rounds_completed": len(history),
        "stabilized": stabilized,
        "refinement_history": history,
        "source_input_sha256": manifest["source_input_sha256"],
        "equations_compressed_sha256": manifest["compressed_jsonl_sha256"],
        "scalar_rows": m,
        "global_columns": n,
        "coefficient_nonzeros": nnz,
        "component_count": int(component_count),
        "nontrivial_component_count": len(component_fingerprints),
        "distinct_component_fingerprints": len(groups),
        "repeated_fingerprint_classes": len(repeated),
        "components_in_repeated_fingerprint_classes": sum(item["component_count"] for item in repeated),
        "largest_repeated_fingerprint_classes": repeated[:100],
        "elapsed_seconds": round(time.time() - started, 3),
        "interpretation": "A stable 1-WL partition is the coarsest equitable partition reached by this labelled 1-WL refinement from the specified initial coloring. Equal final component fingerprints still do not prove graph isomorphism.",
        "scope_limit": "Bipartite incidence graph with edge labels in F5 only; no canonical graph-isomorphism certificate, matrix equivalence, or nonlinear conjugacy."
    }
    args.output_dir.mkdir(parents=True, exist_ok=True)
    target = args.output_dir / "borromean_stage583cs_wl_stabilization.json"
    target.write_text(json.dumps(result, indent=2, sort_keys=True) + "\n")
    print(json.dumps(result, sort_keys=True))

if __name__ == "__main__":
    main()
