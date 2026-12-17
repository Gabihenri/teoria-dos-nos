#!/usr/bin/env python3
"""AH.7.404: abelianized transition data for adjacent graph-tree presentations."""
import importlib.util
from pathlib import Path

HERE = Path(__file__).resolve().parent


def _load(filename, name):
    spec = importlib.util.spec_from_file_location(name, HERE / filename)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


AH401 = _load("verify_stage583cz3ah7_401_all_graph_tree_maps.py", "ah7404_401")
AH402 = _load("verify_stage583cz3ah7_402_tree_exchange_graph.py", "ah7404_402")


def _determinant(matrix):
    """Exact integer determinant by fraction-free Bareiss elimination."""
    a = [list(map(int, row)) for row in matrix]
    n = len(a)
    sign, previous = 1, 1
    for k in range(n - 1):
        pivot = next((i for i in range(k, n) if a[i][k] != 0), None)
        if pivot is None:
            return 0
        if pivot != k:
            a[k], a[pivot] = a[pivot], a[k]
            sign *= -1
        value = a[k][k]
        for i in range(k + 1, n):
            for j in range(k + 1, n):
                numerator = a[i][j] * value - a[i][k] * a[k][j]
                if numerator % previous:
                    raise ArithmeticError("Bareiss division was not exact")
                a[i][j] = numerator // previous
        for i in range(k + 1, n):
            a[i][k] = 0
        previous = value
    return sign * a[-1][-1]


def _exponent_matrix(words, rank=5):
    matrix = [[0] * rank for _ in range(rank)]
    if len(words) != rank:
        raise AssertionError("expected five survivor images")
    for row, word in enumerate(words):
        for letter in word:
            if not 1 <= abs(letter) <= rank:
                raise AssertionError(f"cellular letter outside F{rank}: {letter}")
            matrix[row][abs(letter) - 1] += 1 if letter > 0 else -1
    return matrix


def verify():
    graph = AH402.verify()
    maps = AH401.verify()
    tree_records = maps["tree_records"]
    by_tree = {tuple(record["tree_edges"]): record for record in tree_records}
    if len(by_tree) != 8:
        raise AssertionError("expected one geometric presentation map for each of eight trees")

    basis_data = {}
    for tree, record in by_tree.items():
        names = record["survivor_names"]
        images = record["survivor_cellular_images"]
        if len(names) != 5 or set(names) != set(images):
            raise AssertionError(f"incomplete survivor data for tree {tree}")
        ordered_words = [images[name] for name in names]
        matrix = _exponent_matrix(ordered_words)
        determinant = _determinant(matrix)
        if abs(determinant) != 1:
            raise AssertionError(
                f"tree {tree} survivor abelianization is not unimodular: det={determinant}"
            )
        basis_data[tree] = {
            "survivor_names": names,
            "survivor_images": images,
            "abelianization_matrix_rows": matrix,
            "abelianization_determinant": determinant,
        }

    transitions = []
    for exchange in graph["elementary_exchanges"]:
        source_tree = tuple(graph["maximal_trees"][exchange["source_tree"]])
        target_tree = tuple(graph["maximal_trees"][exchange["target_tree"]])
        source = basis_data[source_tree]
        target = basis_data[target_tree]
        # Both tuples are expressed in the same fixed cellular F5 basis.
        # This is exact transition data after abelianization, not a free-word inverse.
        transitions.append({
            "source_tree_index": exchange["source_tree"],
            "target_tree_index": exchange["target_tree"],
            "removed_edge": exchange["removed_edge"],
            "added_edge": exchange["added_edge"],
            "source_generators": source["survivor_names"],
            "target_generators": target["survivor_names"],
            "source_to_cellular_abelianization": source["abelianization_matrix_rows"],
            "target_to_cellular_abelianization": target["abelianization_matrix_rows"],
            "source_determinant": source["abelianization_determinant"],
            "target_determinant": target["abelianization_determinant"],
        })
    if len(transitions) != 18:
        raise AssertionError(f"expected 18 adjacent-basis comparisons, got {len(transitions)}")
    return {
        "tree_count": len(basis_data),
        "exchange_count": len(transitions),
        "all_eight_abelianization_matrices_unimodular": True,
        "all_18_adjacent_transitions_have_two_unimodular_sides": True,
        "tree_abelianization_data": {
            str(list(tree)): data for tree, data in basis_data.items()
        },
        "adjacent_transition_data": transitions,
        "scope": (
            "Exact abelianized transition data for the eight AH.401 survivor "
            "tuples in the common cellular F5 basis. Determinant ±1 is necessary "
            "for a free-group basis but does not provide a nonabelian inverse, "
            "a Nielsen sequence, or a two-sided isomorphism certificate."
        ),
    }


if __name__ == "__main__":
    print(verify())
