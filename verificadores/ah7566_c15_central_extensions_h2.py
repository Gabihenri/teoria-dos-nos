#!/usr/bin/env python3
"""AH.7.566-C15: identify finite central-extension gauge orbits with H^2(Γ; F2)."""
import importlib.util
from itertools import product
from pathlib import Path

def load(name, path):
    spec = importlib.util.spec_from_file_location(name, Path(path))
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module

audit = load("ah7531", "verificadores/ah7531_c15_full_class2_relation_audit.py")
uct = load("ah7473", "verificadores/ah7473_c15_bockstein_mod2_dimensions.py")
base = audit.base


def transform(params, H, a, u):
    c, b, q = params[:6], params[6:10], params[10]
    bp = tuple((b[j] + u[j] + sum(H[i][j] * u[i] for i in range(4))) % 2
               for j in range(4))
    qp = (q + sum(a[i] * u[i] for i in range(4))) % 2
    return tuple(c) + bp + (qp,)


def main():
    expected_orbits = {"M1": 64, "M2": 16, "M3": 16}
    all_u = list(product((0, 1), repeat=4))
    for name, model in base.MODELS.items():
        H, a = model["H"], model["a"]
        # The base group presentation is an extension of Z^4 by C2.
        assert tuple(tuple(sum(H[i][k] * H[k][j] for k in range(4))
                           for j in range(4)) for i in range(4)) == tuple(
                               tuple(int(i == j) for j in range(4)) for i in range(4))
        assert tuple(sum(H[i][j] * a[j] for j in range(4)) for i in range(4)) == tuple(a)

        valid = {p for p in product((0, 1), repeat=11) if audit.valid(H, a, p)}
        unseen = set(valid)
        orbit_count = 0
        while unseen:
            p = min(unseen)
            orbit = {transform(p, H, a, u) for u in all_u}
            assert orbit <= valid, "lift-change action must preserve extension consistency"
            # The action law follows from linearity over F2.
            for u in all_u:
                for v in all_u:
                    uv = tuple((u[i] + v[i]) % 2 for i in range(4))
                    assert transform(transform(p, H, a, u), H, a, v) == transform(p, H, a, uv)
            unseen -= orbit
            orbit_count += 1
        assert orbit_count == expected_orbits[name]

        torsion_rank = uct.DATA[name]["T_rank"]
        h2_dimension = 2 + 2 * torsion_rank  # UCT applied to AH.7.470.
        assert orbit_count == 2 ** h2_dimension
        print(f"{name}: valid lifted presentations={len(valid)}, "
              f"gauge orbits={orbit_count}, dim H^2(Γ;F2)={h2_dimension}")

    print("PASS: presentation-extension orbits agree with independently computed H^2 dimensions.")
    print("The bijection is proved structurally in AH.7.566; this CI verifies the finite census.")
    print("Scope: central extensions by C2 with trivial action; no conclusion about Wh(C15).")


if __name__ == "__main__":
    main()
