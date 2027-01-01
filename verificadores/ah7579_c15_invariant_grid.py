#!/usr/bin/env python3
"""AH.7.579-C15: rational invariant grid and finite equivariant subdivision criterion."""
from itertools import product

MODELS = {
    "M1": {"H": ((-1,0,0,0),(0,-1,0,0),(2,0,1,0),(0,6,0,1)), "a": (0,0,1,0)},
    "M2": {"H": ((-1,0,0,0),(0,1,0,2),(3,0,1,0),(0,0,0,-1)), "a": (0,1,0,0)},
    "M3": {"H": ((-1,0,0,0),(0,1,0,2),(3,0,1,1),(0,0,0,-1)), "a": (0,1,0,0)},
}
I = tuple(tuple(int(i == j) for j in range(4)) for i in range(4))

def mm(A, B):
    return tuple(tuple(sum(A[i][k]*B[k][j] for k in range(4))
                       for j in range(4)) for i in range(4))

def image_grid(H, a, N, x):
    # x is an integer grid coordinate modulo N; f(x/N)=Hx/N+a/2.
    return tuple((sum(H[i][j]*x[j] for j in range(4)) + (N//2)*a[i]) % N
                 for i in range(4))

def main():
    N = 2
    for name, d in MODELS.items():
        H, a = d["H"], d["a"]
        assert mm(H,H) == I
        assert tuple(sum(H[i][j]*a[j] for j in range(4)) for i in range(4)) == a
        assert all(v % 1 == 0 for v in a)
        seen = set()
        for x in product(range(N), repeat=4):
            y = image_grid(H,a,N,x)
            seen.add(y)
            # Applying f twice is identity on T^4 because f^2=T_a.
            assert image_grid(H,a,N,y) == x
        assert len(seen) == N**4
        print(f"{name}: invariant grid vertices={N**4}; affine map is an involutive permutation.")

    print("The grid is a finite invariant vertex set, not yet a triangulation.")
    print("A finite rational polyhedral complex is obtained by common refinement")
    print("of a cubical grid and its affine image; include both orbit translates.")
    print("Barycentric subdivision of that invariant common refinement is")
    print("simplicial and equivariant. Since the action is free (AH.457),")
    print("the quotient is a finite triangulated model of the flat manifold.")
    print("PASS: grid-level invariance and involution verified exactly.")
    print("OPEN: explicit cells, face maps, chain matrices, and bar comparison.")
if __name__ == "__main__":
    main()
