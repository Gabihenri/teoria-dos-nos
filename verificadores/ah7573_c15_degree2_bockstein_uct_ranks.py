#!/usr/bin/env python3
"""AH.7.573-C15: exact UCT dimensions for the degree-two integral Bockstein."""
# AH.7.470 supplies H^2(Z)=Z^2 + (Z/2)^r and
# H^3(Z)=Z^2 + (Z/2)^r for the three models.
# The coefficient sequence 0 -> Z --2--> Z -> F2 -> 0 gives
# 0 -> H^2(Z)/2 -> H^2(F2) --beta--> H^3(Z)[2] -> 0.

DATA = {
    "M1": {"b2": 2, "tor_h2": 2, "tor_h3": 2, "dim_h2_f2": 6},
    "M2": {"b2": 2, "tor_h2": 1, "tor_h3": 1, "dim_h2_f2": 4},
    "M3": {"b2": 2, "tor_h2": 1, "tor_h3": 1, "dim_h2_f2": 4},
}


def main():
    for name, d in DATA.items():
        r = d["tor_h3"]
        reduction_rank = d["b2"] + d["tor_h2"]
        h2f2_dim = d["b2"] + 2 * d["tor_h2"]
        target_2_torsion_rank = r
        kernel_rank = reduction_rank
        image_rank = h2f2_dim - kernel_rank

        assert d["tor_h2"] == d["tor_h3"]
        assert h2f2_dim == d["dim_h2_f2"]
        assert kernel_rank == d["b2"] + d["tor_h2"]
        assert image_rank == target_2_torsion_rank
        assert kernel_rank + image_rank == h2f2_dim

        print(f"{name}: dim H2(F2)={h2f2_dim}")
        print(f"{name}: rank of integral-reduction image={reduction_rank}")
        print(f"{name}: rank ker(beta_2)={kernel_rank}")
        print(f"{name}: rank im(beta_2)=rank H3(Z)[2]={image_rank}")

    print("PASS: the coefficient exact sequence forces Bockstein ranks 2,1,1.")
    print("The kernel is exactly im(H2(Z) -> H2(F2)), not a newly chosen complement.")
    print("This is a dimension certificate only: it does not identify explicit")
    print("kernel coordinates in the AH.567 basis or evaluate AH.572 cocycles")
    print("on explicit integral H2 cycles. No Whitehead-torsion conclusion.")


if __name__ == "__main__":
    main()
