#!/usr/bin/env python3
"""AH.7.577-C15: audit the exact-sequence dependency behind Sq1 ranks."""
# This verifier deliberately separates theorem-level deductions from
# coordinate-level computations. It imports no guessed matrix entries.

MODELS = {
    "M1": {"b2": 2, "t2": 2, "t3": 2, "h2f2": 6},
    "M2": {"b2": 2, "t2": 1, "t3": 1, "h2f2": 4},
    "M3": {"b2": 2, "t2": 1, "t3": 1, "h2f2": 4},
}


def main():
    for name, d in MODELS.items():
        # UCT for cohomology with F2 coefficients:
        # dim H^2(F2) = dim H^2(Z)/2 + dim H^3(Z)[2].
        reduction_dim = d["b2"] + d["t2"]
        torsion_target_dim = d["t3"]
        assert d["t2"] == d["t3"]
        assert reduction_dim + torsion_target_dim == d["h2f2"]

        # Exact coefficient sequence:
        # ker(beta_2) = im(reduction), im(beta_2) = H^3(Z)[2].
        beta_rank = torsion_target_dim
        beta_kernel = reduction_dim
        assert beta_rank + beta_kernel == d["h2f2"]

        # Since H^3(Z)=Z^2+(Z/2)^r, reduction is injective on
        # H^3(Z)[2]. Therefore rho_2 beta_2 and beta_2 have equal rank.
        sq1_rank = beta_rank
        sq1_kernel = d["h2f2"] - sq1_rank
        assert sq1_rank == d["t3"]
        assert sq1_kernel == beta_kernel

        print(f"{name}: dim H2(F2)={d['h2f2']}")
        print(f"{name}: dim im(reduction)={reduction_dim}")
        print(f"{name}: rank beta_2={beta_rank}; dim ker beta_2={beta_kernel}")
        print(f"{name}: rank Sq1={sq1_rank}; dim ker Sq1={sq1_kernel}")

    print("PASS: all rank/kernel values follow from exact sequences and")
    print("the established additive integral cohomology groups.")
    print("Classification: theorem-level dimension result, conditional on AH.470.")
    print("No matrix coordinates or explicit kernel generators are computed.")
    print("No claim about Whitehead torsion.")


if __name__ == "__main__":
    main()
