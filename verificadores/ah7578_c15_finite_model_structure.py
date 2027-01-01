#!/usr/bin/env python3
"""AH.7.578-C15: structural audit for a finite model of the Bieberbach extension.

This is intentionally a specification/audit, not a fabricated finite resolution.
The group is an extension 1 -> Z^4 -> Gamma -> C2 -> 1 with affine factor a.
The LHS E2 page is identified, while extension-dependent differentials and
chain comparison maps remain uncomputed.
"""
MODELS = {
    "M1": {"H": ((-1,0,0,0),(0,-1,0,0),(2,0,1,0),(0,6,0,1)),
           "a": (0,0,1,0)},
    "M2": {"H": ((-1,0,0,0),(0,1,0,2),(3,0,1,0),(0,0,0,-1)),
           "a": (0,1,0,0)},
    "M3": {"H": ((-1,0,0,0),(0,1,0,2),(3,0,1,1),(0,0,0,-1)),
           "a": (0,1,0,0)},
}
I = tuple(tuple(int(i == j) for j in range(4)) for i in range(4))

def mm(A, B):
    return tuple(tuple(sum(A[i][k]*B[k][j] for k in range(4))
                       for j in range(4)) for i in range(4))

def main():
    for name, d in MODELS.items():
        H, a = d["H"], d["a"]
        assert mm(H, H) == I
        assert all(sum(H[i][j]*a[j] for j in range(4)) == a[i]
                   for i in range(4))
        # The affine lift x -> Hx + a/2 squares to translation by a.
        print(f"{name}: H^2=I, Ha=a; affine square is T_a.")

    print("LHS setup: E2^{p,q}=H^p(C2; H^q(Z^4; F2)).")
    print("H^q(Z^4;F2)=Lambda^q(H^1(Z^4;F2)); C2 acts through H mod 2.")
    print("The extension class is non-split in general and can affect")
    print("transgressions/higher differentials and the multiplicative structure.")
    print("A finite answer requires an explicit twisted resolution or")
    print("equivariant finite CW chain complex plus comparison maps to bar chains.")
    print("PASS: extension data and prerequisites audited; no resolution claimed.")
    print("OPEN: construct differentials through degree 4 and certify chain maps.")
    print("OPEN: compute H_3(F2) cycles and evaluate AH.572 cocycles on them.")

if __name__ == "__main__":
    main()
