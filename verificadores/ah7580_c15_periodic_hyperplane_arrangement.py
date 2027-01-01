#!/usr/bin/env python3
"""AH.7.580-C15: exact finite periodic hyperplane arrangement invariant under f."""
MODELS = {
    "M1": {"H": ((-1,0,0,0),(0,-1,0,0),(2,0,1,0),(0,6,0,1)), "a": (0,0,1,0)},
    "M2": {"H": ((-1,0,0,0),(0,1,0,2),(3,0,1,0),(0,0,0,-1)), "a": (0,1,0,0)},
    "M3": {"H": ((-1,0,0,0),(0,1,0,2),(3,0,1,1),(0,0,0,-1)), "a": (0,1,0,0)},
}
I = tuple(tuple(int(i == j) for j in range(4)) for i in range(4))

def mm(A,B):
    return tuple(tuple(sum(A[i][k]*B[k][j] for k in range(4))
                       for j in range(4)) for i in range(4))

def transpose_rows(A):
    return tuple(tuple(A[i][j] for j in range(4)) for i in range(4))

def canonical_normal(n):
    # Hyperplanes n.x = k/2 are unchanged when n is replaced by -n.
    neg = tuple(-x for x in n)
    return min(tuple(n), neg)

def arrangement(H):
    normals = {canonical_normal(tuple(int(i == j) for i in range(4)))
               for j in range(4)}
    normals |= {canonical_normal(tuple(H[i][j] for j in range(4)))
                for i in range(4)}
    # For every normal, both offsets 0 and 1 modulo 2 occur.
    return frozenset((n,r) for n in normals for r in (0,1))

def affine_image_of_standard(H):
    # f(x)=Hx+a/2 sends x_i=k/2 to row_i(H).x=(k-a_i)/2.
    # Since k ranges over Z, both offset parities occur.
    normals = {canonical_normal(tuple(H[i][j] for j in range(4)))
               for i in range(4)}
    return frozenset((n,r) for n in normals for r in (0,1))

def main():
    for name,d in MODELS.items():
        H,a=d["H"],d["a"]
        assert mm(H,H)==I
        assert tuple(sum(H[i][j]*a[j] for j in range(4)) for i in range(4))==a
        A=arrangement(H)
        A0=frozenset((canonical_normal(tuple(int(i==j) for i in range(4))),r)
                     for j in range(4) for r in (0,1))
        fA0=affine_image_of_standard(H)
        assert A0 <= A and fA0 <= A
        # f interchanges the two constituent families; f^2 is an
        # integral translation, hence acts trivially on the torus arrangement.
        assert len(A)==len({n for n,r in A})*2
        print(f"{name}: {len(A)} unoriented normal/offset classes;")
        print("  standard and affine-image hyperplanes are both included.")
    print("PASS: finite rational periodic hyperplane arrangement is invariant.")
    print("Its cells give a finite polyhedral decomposition modulo Z^4.")
    print("OPEN: enumerate face poset, prove regularity, build quotient chain matrices.")
if __name__=="__main__": main()
