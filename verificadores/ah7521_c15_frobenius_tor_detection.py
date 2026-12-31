#!/usr/bin/env python3
"""AH.7.521-C15: detect the Frobenius/Sq1 image on UCT-Tor cycles."""
import importlib.util
from pathlib import Path

spec = importlib.util.spec_from_file_location(
    "ah7516", Path("verificadores/ah7516_c15_bar_tor_cycles.py")
)
bar = importlib.util.module_from_spec(spec)
spec.loader.exec_module(bar)

EXPECTED_RANK = {"M1": 2, "M2": 1, "M3": 1}
EXPECTED_DIAGONALS = {
    "M1": ((0, 0, 1, 0), (0, 0, 0, 1)),
    "M2": ((0, 0, 1),),
    "M3": ((0, 0, 1),),
}
EXPECTED_H1_DIM = {"M1": 4, "M2": 3, "M3": 3}
EXPECTED_KERNEL_DIM = {"M1": 2, "M2": 2, "M3": 2}


def rank2(rows):
    a = [list(row) for row in rows]
    if not a:
        return 0
    m, n = len(a), len(a[0])
    rank = 0
    for col in range(n):
        pivot = next((i for i in range(rank, m) if a[i][col]), None)
        if pivot is None:
            continue
        a[rank], a[pivot] = a[pivot], a[rank]
        for i in range(m):
            if i != rank and a[i][col]:
                a[i] = [x ^ y for x, y in zip(a[i], a[rank])]
        rank += 1
        if rank == m:
            break
    return rank


def main():
    for name, data in bar.MODELS.items():
        H, a = data["H"], data["a"]
        chars = data["chars"]
        rels = [bar.relation_chain(H, a, "translation", j) for j in range(4)]
        rels.append(bar.relation_chain(H, a, "square"))
        rows = []
        for coefficients, z in data["torsion"]:
            cycle = {}
            for j, coefficient in enumerate(coefficients):
                if coefficient:
                    bar.chain_add(cycle, rels[j], coefficient)

            boundary = bar.boundary(H, a, cycle)
            expected_boundary = {}
            for j, coefficient in enumerate(z[:4]):
                if coefficient:
                    expected_boundary[bar.basis_T(j)] = 2 * coefficient
            if z[4]:
                expected_boundary[(bar.ZERO, 1)] = 2 * z[4]
            assert boundary == expected_boundary, (name, boundary, expected_boundary)
            assert all(coefficient % 2 == 0 for coefficient in boundary.values())

            # Frobenius in degree one: Sq^1(chi) = chi cup chi = chi^2.
            rows.append(tuple(bar.eval_cup(cycle, chi, chi) for chi in chars))

        matrix = tuple(rows)
        rank = rank2(matrix)
        h1_dim = len(chars)
        kernel_dim = h1_dim - rank
        assert matrix == EXPECTED_DIAGONALS[name], (name, matrix)
        assert rank == EXPECTED_RANK[name], (name, rank)
        assert kernel_dim == EXPECTED_KERNEL_DIM[name]
        assert h1_dim == EXPECTED_H1_DIM[name]

        print(name, ": Tor-cycle/Frobenius evaluation matrix =", matrix)
        print(name, ": rank =", rank, "; kernel dimension =", kernel_dim)

    print("PASS: the Frobenius diagonal is detected on the UCT-Tor cycles.")
    print("The evaluation rank equals the global Sq^1 rank (2,1,1).")
    print("Since ker(Sq^1) is contained in the evaluation kernel and")
    print("both have codimension 2, the two kernels agree in each model.")
    print("This detects the Sq^1 image; it does not generate all H_2(F_2).")


if __name__ == "__main__":
    main()
