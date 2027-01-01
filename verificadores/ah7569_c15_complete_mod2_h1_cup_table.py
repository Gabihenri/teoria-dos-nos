#!/usr/bin/env python3
"""AH.7.569-C15: complete H1(F2) x H1(F2) -> H2(F2) multiplication tables."""
import importlib.util
from pathlib import Path


def load(name, path):
    spec = importlib.util.spec_from_file_location(name, Path(path))
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


h2 = load("ah7568", "verificadores/ah7568_c15_h2_bar_pairing.py")
bar = h2.bar

# Coordinates use the AH.567 H2 basis:
# M1: (b3,b1,b0,c13,c03,c01); M2/M3: their four-element AH.567 bases.
EXPECTED = {
    "M1": (
        ((0,0,0,0,0,0), (1,1,0,0,0,0), (0,0,1,0,0,0), (0,1,0,0,0,0)),
        ((1,1,0,0,0,0), (0,0,0,0,0,0), (0,0,0,0,1,1), (0,1,0,1,0,0)),
        ((0,0,1,0,0,0), (0,0,0,0,1,1), (0,0,1,0,0,0), (0,0,0,0,0,1)),
        ((0,1,0,0,0,0), (0,1,0,1,0,0), (0,0,0,0,0,1), (0,1,0,0,0,0)),
    ),
    "M2": (
        ((0,0,0,0), (0,0,0,0), (0,1,0,0)),
        ((0,0,0,0), (0,0,0,0), (1,0,0,0)),
        ((0,1,0,0), (1,0,0,0), (1,0,0,0)),
    ),
    "M3": (
        ((0,0,0,0), (0,0,0,0), (1,1,0,0)),
        ((0,0,0,0), (0,0,0,0), (0,1,0,0)),
        ((1,1,0,0), (0,1,0,0), (1,0,0,0)),
    ),
}
EXPECTED_IMAGE_RANK = {"M1": 6, "M2": 2, "M3": 2}


def build_cycles(name, data):
    H, a = data["H"], data["a"]
    cycles = [h2.commutator_cycle(H, a, i, j)
              for i in range(4) for j in range(i+1, 4)]
    rels = [bar.relation_chain(H, a, "translation", j) for j in range(4)]
    rels.append(bar.relation_chain(H, a, "square"))
    for coeffs, z in data["torsion"]:
        C = {}
        for j, n in enumerate(coeffs):
            if n:
                bar.chain_add(C, rels[j], n)
        assert all(v % 2 == 0 for v in bar.boundary(H, a, C).values())
        cycles.append(C)
    for u in h2.INVARIANT_BASES[name]:
        cycles.append(h2.mixed_invariant_cycle(H, a, u))
    return cycles


def main():
    for name, data in bar.MODELS.items():
        params = h2.basis_params(name)
        cycles = build_cycles(name, data)
        pairing = [
            [sum(coef * h2.extension_cocycle(data["H"], data["a"], p, g, h)
                 for (g, h), coef in C.items()) % 2 for p in params]
            for C in cycles
        ]
        dim = len(params)
        assert h2.rank_f2(pairing) == dim

        chars = data["chars"]
        table = []
        for alpha in chars:
            row = []
            for beta in chars:
                y = [h2.cup_value(C, alpha, beta) for C in cycles]
                row.append(h2.solve_unique(pairing, y))
            table.append(tuple(row))
        table = tuple(table)
        assert table == EXPECTED[name], (name, table, EXPECTED[name])
        for i in range(len(chars)):
            for j in range(len(chars)):
                assert table[i][j] == table[j][i]

        products = [table[i][j] for i in range(len(chars))
                    for j in range(len(chars))]
        image_rank = h2.rank_f2(products)
        assert image_rank == EXPECTED_IMAGE_RANK[name]
        assert table[0][0] == (0,) * dim
        assert table[1][1] == (0,) * dim

        print(f"{name}: complete H1(F2) basis size={len(chars)}, "
              f"H2(F2) dimension={dim}, cup-image rank={image_rank}")
        if name == "M1":
            mixed = table[2][3]
            assert mixed == (0,0,0,0,0,1)
            print("M1: extra-class product u1 cup u2 = [c01] (nonzero).")
        else:
            print(f"{name}: unique extra-class square = {table[2][2]}.")

        print(f"{name}: full ordered cup table in AH.567 coordinates:")
        for row in table:
            print("  ", row)

    print("PASS: complete degree-(1,1) mod-2 cup tables in M1, M2, and M3.")
    print("M1 cup image is all of H2(F2); M2/M3 cup-image dimensions are 2.")
    print("The remaining open questions concern higher-degree products and Whitehead torsion.")


if __name__ == "__main__":
    main()
