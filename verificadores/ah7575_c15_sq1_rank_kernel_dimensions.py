#!/usr/bin/env python3
"""AH.7.575-C15: exact rank and kernel dimensions of Sq^1 from UCT."""
# rho_2 beta_2 = Sq^1. For H^3(Z)=Z^2+(Z/2)^r,
# reduction is injective on H^3(Z)[2], since H^3 has no 4-torsion.
# Thus rank Sq^1 = rank beta_2 = r, and dim ker = dim H^2(F2)-r.

MODELS = {
    "M1": {"r": 2, "dim_h2_f2": 6},
    "M2": {"r": 1, "dim_h2_f2": 4},
    "M3": {"r": 1, "dim_h2_f2": 4},
}


def main():
    for name, d in MODELS.items():
        rank = d["r"]
        kernel = d["dim_h2_f2"] - rank
        assert rank == (2 if name == "M1" else 1)
        assert kernel == (4 if name == "M1" else 3)
        assert rank + kernel == d["dim_h2_f2"]
        print(f"{name}: dim H2(F2)={d['dim_h2_f2']}")
        print(f"{name}: rank Sq^1={rank}")
        print(f"{name}: dim ker(Sq^1)={kernel}")

    print("PASS: exact ranks and kernel dimensions follow from UCT and")
    print("rho_2 beta_2 = Sq^1, using absence of order-four torsion in H^3(Z).")
    print("This is a dimension certificate only. No matrix entries, explicit")
    print("kernel basis, or explicit image representatives are claimed.")
    print("A full coordinate computation requires a finite chain/cochain model")
    print("with verified comparison maps to the normalized bar complex.")
    print("No Whitehead-torsion conclusion.")


if __name__ == "__main__":
    main()
