#!/usr/bin/env python3
"""AH.7.522-C15: audit the mod-2 cup-pairing rank against UCT dimensions."""
import importlib.util
from pathlib import Path

def load(name, path):
    spec = importlib.util.spec_from_file_location(name, Path(path))
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module

bar = load("ah7516", "verificadores/ah7516_c15_bar_tor_cycles.py")
pair = load("ah7517", "verificadores/ah7517_c15_joint_cup_pairing_rank.py")
uct = load("ah7500", "verificadores/ah7500_c15_uct_homology_mod2.py")

EXPECTED = {"M1": 6, "M2": 4, "M3": 4}

def main():
    for name, data in bar.MODELS.items():
        H, a, chars = data["H"], data["a"], data["chars"]
        pairs = tuple((i, j) for i in range(4) for j in range(i + 1, 4))
        cycles = [pair.comm_cycle(H, a, i, j) for i, j in pairs]
        rels = [bar.relation_chain(H, a, "translation", j) for j in range(4)]
        rels.append(bar.relation_chain(H, a, "square"))
        for coeffs, z in data["torsion"]:
            C = {}
            for j, n in enumerate(coeffs):
                if n:
                    bar.chain_add(C, rels[j], n)
            boundary = bar.boundary(H, a, C)
            target = {}
            for j, n in enumerate(z):
                if n:
                    target[bar.T(tuple(1 if k == j else 0 for k in range(4)))] = 2*n
            if z[4]:
                target[(bar.ZERO, 1)] = 2*z[4]
            assert boundary == target, (name, boundary, target)
            cycles.append(C)

        rows = [pair.evalrow(C, chars) for C in cycles]
        rank = pair.rank2(rows)
        expected = EXPECTED[name]
        print(name, "pairing matrix shape =", (len(rows), len(rows[0])))
        print(name, "rank =", rank, "; UCT dim H2(F2) =", expected)
        print(name, "rank deficiency =", expected - rank)
        assert rank <= expected
        assert len(rows) == 6 + len(data["torsion"])

    print("PASS: exact rank audit of six commutator cycles plus UCT-Tor cycles against UCT dimensions.")
    print("No full H2 basis is asserted unless the pairing rank reaches the UCT dimension.")
    uct.main()

if __name__ == "__main__":
    main()
