#!/usr/bin/env python3
"""Stage 583-CU: exact coefficient-labelled isomorphism inside stable 1-WL cohorts."""
import argparse, gzip, hashlib, io, json, time
from collections import defaultdict
from pathlib import Path

import networkx as nx
import numpy as np
from scipy.sparse import csr_matrix
from scipy.sparse.csgraph import connected_components


def canonical_colors(signatures):
    palette = sorted(set(signatures))
    lut = {signature: color for color, signature in enumerate(palette)}
    return np.fromiter((lut[s] for s in signatures), dtype=np.int64, count=len(signatures))


def build_component_graph(component_nodes, adjacency, colors, m):
    graph = nx.Graph()
    for raw in component_nodes:
        node = int(raw)
        graph.add_node(node, side=int(node >= m), wl_color=int(colors[node]))
    for raw in component_nodes:
        u = int(raw)
        lo, hi = adjacency.indptr[u], adjacency.indptr[u + 1]
        for k in range(lo, hi):
            v = int(adjacency.indices[k])
            if v > u:
                graph.add_edge(u, v, coefficient=int(adjacency.data[k]) % 5)
    return graph


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--equations", type=Path, required=True)
    parser.add_argument("--output-dir", type=Path, required=True)
    parser.add_argument("--max-rounds", type=int, default=32)
    parser.add_argument("--max-components-per-cohort", type=int, default=0,
                        help="0 means all components; positive value caps each repeated WL cohort")
    args = parser.parse_args()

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
    adjacency = csr_matrix((dd, (rr, cc)), shape=(m + n, m + n), dtype=np.int8)
    adjacency.sum_duplicates()
    adjacency.sort_indices()
    if adjacency.nnz != 2 * nnz:
        raise ValueError("unexpected adjacency cardinality")

    component_count, component_labels = connected_components(adjacency, directed=False, return_labels=True)
    degree = np.diff(adjacency.indptr).astype(np.int32)
    initial = [(0 if i < m else 1, int(degree[i])) for i in range(m + n)]
    colors = canonical_colors(initial)
    refinement_history = []
    started = time.time()
    stabilized = False
    for round_number in range(1, args.max_rounds + 1):
        signatures = []
        for vertex in range(m + n):
            lo, hi = adjacency.indptr[vertex], adjacency.indptr[vertex + 1]
            neighborhood = tuple(sorted(
                (int(adjacency.data[k]) % 5, int(colors[adjacency.indices[k]]))
                for k in range(lo, hi)
            ))
            signatures.append((int(vertex >= m), int(colors[vertex]), neighborhood))
        new_colors = canonical_colors(signatures)
        old_count = int(colors.max()) + 1
        new_count = int(new_colors.max()) + 1
        pair_codes = np.unique(colors * np.int64(new_count) + new_colors)
        split_per_old = np.bincount(pair_codes // new_count, minlength=old_count)
        split_count = int(np.count_nonzero(split_per_old > 1))
        refinement_history.append({"round": round_number, "color_classes": new_count,
                                   "old_classes_split": split_count})
        colors = new_colors
        if new_count == old_count:
            stabilized = True
            break
    if not stabilized:
        raise RuntimeError(f"1-WL did not stabilize within {args.max_rounds} rounds")

    counts = np.bincount(component_labels, minlength=component_count)
    order = np.argsort(component_labels, kind="stable")
    offsets = np.concatenate(([0], np.cumsum(counts)))
    fingerprints = defaultdict(list)
    for comp in range(component_count):
        start, end = int(offsets[comp]), int(offsets[comp + 1])
        if end - start <= 1:
            continue
        nodes = order[start:end]
        local = {}
        for raw in nodes:
            node = int(raw)
            key = (int(node >= m), int(colors[node]))
            local[key] = local.get(key, 0) + 1
        fingerprint = tuple(sorted((side, color, amount) for (side, color), amount in local.items()))
        fingerprints[fingerprint].append(comp)

    repeated = [(fp, ids) for fp, ids in fingerprints.items() if len(ids) > 1]
    repeated.sort(key=lambda item: (-len(item[1]), sum(x[2] for x in item[0])))
    node_match = nx.algorithms.isomorphism.categorical_node_match(["side", "wl_color"], [None, None])
    edge_match = nx.algorithms.isomorphism.categorical_edge_match("coefficient", None)

    args.output_dir.mkdir(parents=True, exist_ok=True)
    comparisons_path = args.output_dir / "stage583cu_pairwise_comparisons.jsonl.gz"
    witnesses_path = args.output_dir / "stage583cu_isomorphism_witnesses.jsonl.gz"
    cohort_summaries = []
    total_comparisons = 0
    total_isomorphic = 0
    total_nonisomorphic = 0
    total_components = 0
    total_exact_classes = 0

    with gzip.open(comparisons_path, "wt", encoding="utf-8") as comparisons, \
         gzip.open(witnesses_path, "wt", encoding="utf-8") as witnesses:
        for cohort_index, (fingerprint, component_ids) in enumerate(repeated, 1):
            selected = component_ids
            if args.max_components_per_cohort > 0:
                selected = component_ids[:args.max_components_per_cohort]
            representatives = []
            cohort_comparisons = 0
            cohort_iso = 0
            cohort_noniso = 0
            for comp in selected:
                start, end = int(offsets[comp]), int(offsets[comp + 1])
                graph = build_component_graph(order[start:end], adjacency, colors, m)
                matched_rep = None
                matched_mapping = None
                for rep_id, rep_graph in representatives:
                    matcher = nx.algorithms.isomorphism.GraphMatcher(
                        rep_graph, graph, node_match=node_match, edge_match=edge_match
                    )
                    cohort_comparisons += 1
                    total_comparisons += 1
                    if matcher.is_isomorphic():
                        matched_rep = rep_id
                        matched_mapping = matcher.mapping
                        break
                if matched_rep is None:
                    representatives.append((comp, graph))
                    cohort_noniso += len(representatives) - 1
                    total_nonisomorphic += len(representatives) - 1
                    comparisons.write(json.dumps({
                        "cohort": cohort_index, "component": comp,
                        "representative": None, "isomorphic": None,
                        "note": "Introduced as a new representative; no pairwise negative certificate is claimed."
                    }, separators=(",", ":")) + "\n")
                else:
                    cohort_iso += 1
                    total_isomorphic += 1
                    pairs = sorted((int(a), int(b)) for a, b in matched_mapping.items())
                    mapping_payload = json.dumps(pairs, separators=(",", ":"))
                    mapping_hash = hashlib.sha256(mapping_payload.encode()).hexdigest()
                    witnesses.write(json.dumps({
                        "cohort": cohort_index, "representative_component": matched_rep,
                        "component": comp, "mapping_sha256": mapping_hash,
                        "mapping": pairs
                    }, separators=(",", ":")) + "\n")
                    comparisons.write(json.dumps({
                        "cohort": cohort_index, "component": comp,
                        "representative": matched_rep, "isomorphic": True,
                        "mapping_sha256": mapping_hash, "mapping_size": len(pairs)
                    }, separators=(",", ":")) + "\n")
            total_components += len(selected)
            total_exact_classes += len(representatives)
            cohort_summaries.append({
                "cohort": cohort_index,
                "input_component_count": len(component_ids),
                "processed_component_count": len(selected),
                "row_vertices": sum(v for side, color, v in fingerprint if side == 0),
                "column_vertices": sum(v for side, color, v in fingerprint if side == 1),
                "stable_color_histogram_entries": len(fingerprint),
                "exact_isomorphism_classes_found": len(representatives),
                "components_matching_an_earlier_representative": cohort_iso,
                "components_introduced_as_new_representatives": len(representatives),
                "pairwise_comparisons": cohort_comparisons
            })

    result = {
        "stage": "583-CU-exact-labelled-component-isomorphism",
        "status": "passed",
        "field": "F5",
        "source_input_sha256": manifest["source_input_sha256"],
        "equations_compressed_sha256": manifest["compressed_jsonl_sha256"],
        "scalar_rows": m, "global_columns": n, "coefficient_nonzeros": nnz,
        "component_count": int(component_count),
        "nontrivial_component_count": int(sum(counts > 1)),
        "wl_stabilized": stabilized,
        "wl_rounds_completed": len(refinement_history),
        "wl_final_color_classes": int(colors.max()) + 1,
        "repeated_wl_cohorts": len(repeated),
        "repeated_wl_components_total": sum(len(ids) for _, ids in repeated),
        "components_processed": total_components,
        "exact_isomorphism_classes_found": total_exact_classes,
        "components_matching_representatives": total_isomorphic,
        "pairwise_comparisons": total_comparisons,
        "cohorts": cohort_summaries,
        "witness_file": witnesses_path.name,
        "comparison_file": comparisons_path.name,
        "witness_semantics": "Each witness is a complete bijection from a representative component's global vertex IDs to a component's global vertex IDs; independently checkable by preserving bipartition, stable WL colors, adjacency, and F5 edge labels.",
        "negative_result_semantics": "A component introduced as a new representative was not isomorphic to earlier representatives under the exact GraphMatcher search. This JSONL records the algorithmic outcome, not a standalone formal non-isomorphism certificate.",
        "scope_limit": "Exact graph isomorphism of the coefficient-labelled bipartite incidence graph only. Does not imply matrix equivalence under arbitrary basis changes, nonlinear conjugacy, or geometric equivalence.",
        "elapsed_seconds": round(time.time() - started, 3)
    }
    (args.output_dir / "borromean_stage583cu_exact_isomorphism_f5.json").write_text(
        json.dumps(result, indent=2, sort_keys=True) + "\n"
    )
    print(json.dumps(result, sort_keys=True))


if __name__ == "__main__":
    main()
