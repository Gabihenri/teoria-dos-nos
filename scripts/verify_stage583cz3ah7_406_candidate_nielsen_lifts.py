#!/usr/bin/env python3
"""AH.7.406: lift matrix elementary operations to candidate free-word Nielsen moves."""
import importlib.util
from pathlib import Path

HERE = Path(__file__).resolve().parent
SPEC = importlib.util.spec_from_file_location(
    "ah7406_405", HERE / "verify_stage583cz3ah7_405_abelianized_nielsen_factorization.py"
)
AH405 = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(AH405)
AH404 = AH405.AH404


def _reduce(word):
    out = []
    for letter in word:
        if out and out[-1] == -letter:
            out.pop()
        else:
            out.append(letter)
    return tuple(out)


def _inverse(word):
    return tuple(-x for x in reversed(word))


def _power(word, exponent):
    if exponent < 0:
        return _power(_inverse(word), -exponent)
    result = ()
    for _ in range(exponent):
        result = _reduce(result + word)
    return result


def _abelianization(words, rank=5):
    matrix = [[0] * rank for _ in words]
    for i, word in enumerate(words):
        for letter in word:
            if abs(letter) > rank or letter == 0:
                raise ValueError("word letter outside the cellular basis")
            matrix[i][abs(letter) - 1] += 1 if letter > 0 else -1
    return matrix


def _apply_inverse_row_operation_to_words(words, operation):
    """Lift the inverse of one matrix row operation to a Nielsen move."""
    result = list(words)
    kind = operation["kind"]
    if kind == "swap":
        i, j = operation["i"], operation["j"]
        result[i], result[j] = result[j], result[i]
    elif kind == "sign":
        i = operation["i"]
        result[i] = _inverse(result[i])
    else:
        # The recorded row operation is row_i += k row_j.
        # Its inverse is row_i -= k row_j, lifted as w_i -> w_i w_j^(-k).
        i, j, k = operation["target"], operation["source"], operation["multiple"]
        result[i] = _reduce(result[i] + _power(result[j], -k))
    return result


def _candidate_lift(source_words, reduction_operations):
    words = list(source_words)
    # If E_m ... E_1 U = I, then U = E_1^-1 ... E_m^-1.
    # Applying E_m^-1 first and E_1^-1 last realizes that product on row tuples.
    for operation in reversed(reduction_operations):
        words = _apply_inverse_row_operation_to_words(words, operation)
    return words


def verify():
    base = AH404.verify()
    graph = AH404.AH402.verify()
    records = {tuple(r["tree_edges"]): r for r in AH404.AH401.verify()["tree_records"]}
    data = base["tree_abelianization_data"]
    results = []
    for item in base["adjacent_transition_data"]:
        source_tree = tuple(graph["maximal_trees"][item["source_tree_index"]])
        target_tree = tuple(graph["maximal_trees"][item["target_tree_index"]])
        source_record, target_record = records[source_tree], records[target_tree]
        source_names = source_record["survivor_names"]
        target_names = target_record["survivor_names"]
        source_words = [tuple(source_record["survivor_cellular_images"][n]) for n in source_names]
        target_words = [tuple(target_record["survivor_cellular_images"][n]) for n in target_names]

        source_matrix = data[str(list(source_tree))]["abelianization_matrix_rows"]
        target_matrix = data[str(list(target_tree))]["abelianization_matrix_rows"]
        relative = AH405._matmul(target_matrix, AH405._inverse_unimodular(source_matrix))
        reduction = AH405._factor_row_operations(relative)
        candidate = _candidate_lift(source_words, reduction)
        candidate_matrix = _abelianization(candidate)
        if candidate_matrix != target_matrix:
            raise AssertionError("lifted Nielsen candidates do not realize target abelianization")

        exact = [candidate[i] == target_words[i] for i in range(5)]
        results.append({
            "source_tree_index": item["source_tree_index"],
            "target_tree_index": item["target_tree_index"],
            "removed_edge": item["removed_edge"],
            "added_edge": item["added_edge"],
            "candidate_words": [list(w) for w in candidate],
            "target_words": [list(w) for w in target_words],
            "candidate_and_target_abelianizations_agree": True,
            "coordinatewise_free_word_equalities": exact,
            "coordinatewise_exact_match_count": sum(exact),
            "full_free_basis_match": all(exact),
        })

    return {
        "adjacent_transition_count": len(results),
        "all_candidate_lifts_reproduce_target_abelianization": True,
        "full_free_basis_match_count": sum(r["full_free_basis_match"] for r in results),
        "coordinatewise_exact_match_total": sum(r["coordinatewise_exact_match_count"] for r in results),
        "transitions": results,
        "scope": (
            "Each GL(5,Z) factorization was lifted to one deterministic sequence "
            "of free-group Nielsen moves. Agreement of abelianizations is verified, "
            "but a lift need not equal the independently constructed target tuple. "
            "Only coordinatewise free-word equality certifies that this particular "
            "lift realizes the target; no such equality is inferred from matrices."
        ),
    }


if __name__ == "__main__":
    print(verify())
