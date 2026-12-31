#!/usr/bin/env python3
"""AH.7.526-C15: reconcile Bockstein classes with the cohomological UCT."""
DATA = {
    "M1": {"b2": 2, "tor_h2": 2, "tor_h1": 2, "bockstein_rank": 2},
    "M2": {"b2": 2, "tor_h2": 1, "tor_h1": 1, "bockstein_rank": 1},
    "M3": {"b2": 2, "tor_h2": 1, "tor_h1": 1, "bockstein_rank": 1},
}

def main():
    for name, d in DATA.items():
        # Cohomological UCT over F2:
        # 0 -> Ext(H_1(Z),F2) -> H^2(X;F2)
        #   -> Hom(H_2(Z),F2) -> 0.
        ext_dim = d["tor_h1"]
        hom_dim = d["b2"] + d["tor_h2"]
        total = ext_dim + hom_dim
        assert d["bockstein_rank"] == ext_dim
        assert total == (6 if name == "M1" else 4)
        quotient_after_bockstein = total - d["bockstein_rank"]
        assert quotient_after_bockstein == hom_dim
        print(name, "Ext(H1,F2) dimension =", ext_dim)
        print(name, "Bockstein rank =", d["bockstein_rank"])
        print(name, "Hom(H2,F2) dimension =", hom_dim)
        print(name, "dim H2(F2) =", total)
        print(name, "dimension remaining after Bockstein image =", quotient_after_bockstein)
    print("PASS: Bockstein ranks saturate the Ext(H1,F2) term in cohomological UCT.")
    print("The remaining quotient has dimensions 4,3,3 and is identified by UCT with Hom(H2(Z),F2).")
    print("No explicit cocycle basis for this quotient and no Whitehead class are claimed.")

if __name__ == "__main__":
    main()
