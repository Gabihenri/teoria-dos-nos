#!/usr/bin/env python3
"""AH.7.572-C15: explicit integral Bockstein 3-cocycles from the AH.567 H2 basis."""
import importlib.util
from itertools import product
from pathlib import Path


def load(name, path):
    spec = importlib.util.spec_from_file_location(name, Path(path))
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


h2 = load("ah7568", "verificadores/ah7568_c15_h2_bar_pairing.py")
bar = h2.bar


def delta2(H, a, f, g, h, k):
    gh = bar.mul(H, a, g, h)
    hk = bar.mul(H, a, h, k)
    return f(h, k) - f(gh, k) + f(g, hk) - f(g, h)


def beta3(H, a, f, g, h, k):
    """Integral Bockstein cocycle delta(lift(f))/2."""
    numerator = delta2(H, a, f, g, h, k)
    assert numerator % 2 == 0, (g, h, k, numerator)
    return numerator // 2


def delta3(H, a, B, g, h, k, ell):
    gh = bar.mul(H, a, g, h)
    hk = bar.mul(H, a, h, k)
    kl = bar.mul(H, a, k, ell)
    return (B(h, k, ell) - B(gh, k, ell) + B(g, hk, ell)
            - B(g, h, kl) + B(g, h, k))


def samples():
    out = [bar.ID]
    for i in range(4):
        for n in (-2, -1, 1, 2):
            v = tuple(n if j == i else 0 for j in range(4))
            out.extend((bar.T(v), (v, 1)))
    out.extend([
        ((1,1,0,0),0), ((0,1,1,0),1), ((1,0,0,1),1),
        ((-1,2,0,1),0), ((2,-1,1,0),1)
    ])
    return tuple(dict.fromkeys(out))


def main():
    S = samples()
    for name, data in bar.MODELS.items():
        H, a = data["H"], data["a"]
        params = h2.basis_params(name)
        representatives = []
        for index, p in enumerate(params):
            def f(g, k, p=p):
                return h2.extension_cocycle(H, a, p, g, k)
            # The AH.567 factor-set cocycle is normalized and F2-valued.
            assert f(bar.ID, bar.ID) == 0
            for g, k in product(S, repeat=2):
                assert f(bar.ID, g) == 0
                assert f(g, bar.ID) == 0
            # The Bockstein is an integral normalized 3-cocycle.
            def B(g, k, ell, f=f):
                return beta3(H, a, f, g, k, ell)
            for g, k, ell in product(S, repeat=3):
                assert delta2(H, a, f, g, k, ell) % 2 == 0
                if bar.ID in (g, k, ell):
                    assert B(g, k, ell) == 0
            for g, k, ell, m in product(S, repeat=4):
                assert delta3(H, a, B, g, k, ell, m) == 0
            representatives.append(B)
            print(f"{name}: AH.567 basis class {index+1}/{len(params)} "
                  "has explicit integral Bockstein 3-cocycle.")
        print(f"{name}: constructed {len(representatives)} normalized integral "
              "degree-three cocycle formulas.")
        print(f"{name}: UCT predicts Bockstein image rank "
              f"{2 if name == 'M1' else 1}; nonzero/independent combinations "
              "are not inferred from cocycle identities alone.")

    print("PASS: explicit delta(lift(f))/2 formulas are integral normalized 3-cocycles.")
    print("The cocycle identity follows algebraically from delta^2=0.")
    print("Open: determine the kernel and image coordinates in H^3(Z),")
    print("and pair these representatives with explicit H_2 torsion cycles.")
    print("No Whitehead-torsion conclusion is claimed.")


if __name__ == "__main__":
    main()
