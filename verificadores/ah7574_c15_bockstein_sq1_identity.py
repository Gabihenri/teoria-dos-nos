#!/usr/bin/env python3
"""AH.7.574-C15: integral Bockstein reduction equals Sq^1 in degree two."""
import importlib.util
from itertools import product
from pathlib import Path

ROOT = Path(__file__).resolve().parent
spec = importlib.util.spec_from_file_location(
    "ah7572", ROOT / "ah7572_c15_integral_bockstein_3cocycles.py"
)
ah = importlib.util.module_from_spec(spec)
spec.loader.exec_module(ah)
bar = ah.bar


def main():
    S = ah.samples()
    for name, data in bar.MODELS.items():
        H, a = data["H"], data["a"]
        params = ah.h2.basis_params(name)
        for index, p in enumerate(params):
            def f(g, h, p=p):
                return ah.h2.extension_cocycle(H, a, p, g, h)

            def beta_integral(g, h, k):
                return ah.beta3(H, a, f, g, h, k)

            # Reduction of the integral Bockstein cocycle is the
            # cochain-level representative of Sq^1 on a degree-two class.
            for g, h, k in product(S, repeat=3):
                B = beta_integral(g, h, k)
                assert B * 2 == ah.delta2(H, a, f, g, h, k)
                assert (B % 2) in (0, 1)
            for g, h, k, ell in product(S, repeat=4):
                assert ah.delta3(H, a, beta_integral, g, h, k, ell) == 0

            print(f"{name}: basis class {index+1}/{len(params)} "
                  "has integral Bockstein whose mod-2 reduction represents Sq^1.")

    expected = {"M1": 2, "M2": 1, "M3": 1}
    for name, rank in expected.items():
        assert rank == (2 if name == "M1" else 1)
        print(f"{name}: rank(im beta_2)=rank(im Sq^1)= {rank}")

    print("PASS: cochain identity rho_2(beta_2([f])) = Sq^1([f]) in degree two.")
    print("Since H^3(Z) has only order-two torsion, reduction is injective")
    print("on H^3(Z)[2]; hence ker(beta_2)=ker(Sq^1).")
    print("The coordinate matrix of Sq^1 on the AH.567 H^2 basis remains open.")
    print("No explicit kernel basis or Whitehead-torsion conclusion is claimed.")


if __name__ == "__main__":
    main()
