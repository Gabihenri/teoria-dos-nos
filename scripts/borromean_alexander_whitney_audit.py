#!/usr/bin/env python3
"""Alexander-Whitney diagonal audit on the Stage 232 semisimplicial model."""
from collections import Counter, defaultdict
from pathlib import Path
import runpy

BASE = Path(__file__).with_name("borromean_semisimplicial_core.py")
core = runpy.run_path(str(BASE))
cells, closure = core["build_local_face_posets"]()
flags = core["all_local_flags"](cells, closure)
groups, root_of = core["quotient_flags"](flags)
simplices, boundaries = core["boundary_matrices"](groups, root_of)


def face(root, position):
    representative = groups[root][0]
    subflag = representative[:position] + representative[position + 1:]
    return root_of[subflag]


def boundary_tensor_left(simplex, coefficient, output):
    dimension = len(groups[simplex][0]) - 1
    if dimension == 0:
        return
    for i in range(dimension + 1):
        output[(face(simplex, i), None)] += coefficient * (-1) ** i


def diagonal(root):
    representative = groups[root][0]
    result = Counter()
    for split in range(len(representative)):
        front = representative[:split + 1]
        back = representative[split:]
        result[(root_of[front], root_of[back])] += 1
    return result


def tensor_boundary(tensor):
    result = Counter()
    for (left, right), coefficient in tensor.items():
        if left is None or right is None:
            continue
        left_dim = len(groups[left][0]) - 1
        right_dim = len(groups[right][0]) - 1
        if left_dim:
            for i in range(left_dim + 1):
                result[(face(left, i), right)] += coefficient * (-1) ** i
        if right_dim:
            for i in range(right_dim + 1):
                result[(left, face(right, i))] += coefficient * (-1) ** (left_dim + i)
    return Counter({key: value for key, value in result.items() if value})


def diagonal_of_boundary(root):
    result = Counter()
    dimension = len(groups[root][0]) - 1
    if dimension == 0:
        return result
    for i in range(dimension + 1):
        for pair, coefficient in diagonal(face(root, i)).items():
            result[pair] += (-1) ** i * coefficient
    return Counter({key: value for key, value in result.items() if value})


def check_diagonal_chain_map():
    total_terms = Counter()
    for dimension in range(4):
        for root in simplices[dimension]:
            delta = diagonal(root)
            total_terms[dimension] += sum(delta.values())
            lhs = tensor_boundary(delta)
            rhs = diagonal_of_boundary(root)
            assert lhs == rhs, (
                "Alexander-Whitney is not a chain map",
                dimension, root, lhs - rhs
            )
    return total_terms


def coboundary(cochain, degree):
    """Evaluate delta(cochain) on all (degree+1)-simplices."""
    result = {}
    for root in simplices[degree + 1]:
        value = 0
        for i in range(degree + 2):
            value += (-1) ** i * cochain.get(face(root, i), 0)
        result[root] = value
    return result


def cup(left, left_degree, right, right_degree):
    """Alexander-Whitney cup product of cochains."""
    result = {}
    total_degree = left_degree + right_degree
    for root in simplices[total_degree]:
        representative = groups[root][0]
        front = root_of[representative[:left_degree + 1]]
        back = root_of[representative[left_degree:]]
        result[root] = left.get(front, 0) * right.get(back, 0)
    return result


def check_leibniz_over_integers():
    # Deterministic integer-valued test cochains, not claimed to represent
    # meridian classes or cocycles.
    tests = 0
    for p in range(3):
        for q in range(3 - p):
            left = {
                root: ((i * 7 + 3) % 5) - 2
                for i, root in enumerate(simplices[p])
            }
            right = {
                root: ((i * 11 + 1) % 7) - 3
                for i, root in enumerate(simplices[q])
            }
            lhs = coboundary(cup(left, p, right, q), p + q)
            dleft = coboundary(left, p) if p < 3 else {}
            dright = coboundary(right, q) if q < 3 else {}
            first = cup(dleft, p + 1, right, q) if p + q + 1 <= 3 else {}
            second = cup(left, p, dright, q + 1) if p + q + 1 <= 3 else {}
            for root in simplices[p + q + 1]:
                rhs = first.get(root, 0) + (-1) ** p * second.get(root, 0)
                assert lhs[root] == rhs, (p, q, root, lhs[root], rhs)
            tests += 1
    return tests


def main():
    counts = {d: len(simplices[d]) for d in range(4)}
    assert counts == {0: 128, 1: 800, 2: 1248, 3: 576}
    terms = check_diagonal_chain_map()
    tests = check_leibniz_over_integers()
    print("Semisimplicial simplex counts:", counts)
    print("Alexander-Whitney diagonal terms by dimension:", dict(sorted(terms.items())))
    print("Diagonal is a chain map: PASS (all simplices, integral coefficients)")
    print("Cochain cup product Leibniz identity: PASS", tests, "degree-pair tests over Z")
    print("Meridian cocycles: NOT YET IDENTIFIED")
    print("Cup products of the three Borromean meridian classes: NOT COMPUTED")
    print("Massey defining cochains: NOT COMPUTED")


if __name__ == "__main__":
    main()
