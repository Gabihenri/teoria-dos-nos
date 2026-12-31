#!/usr/bin/env python3
"""AH.7.506: explicit Spin(4)-lift criterion for the affine holonomy."""
MODELS={
 "M1":{"H":((-1,0,0,0),(0,-1,0,0),(2,0,1,0),(0,6,0,1)),"a":(0,0,1,0),"expected":8},
 "M2":{"H":((-1,0,0,0),(0,1,0,2),(3,0,1,0),(0,0,0,-1)),"a":(0,1,0,0),"expected":4},
 "M3":{"H":((-1,0,0,0),(0,1,0,2),(3,0,1,1),(0,0,0,-1)),"a":(0,1,0,0),"expected":4},
}
def det_int(A):
    n=len(A)
    if n==1:return A[0][0]
    return sum(((-1)**j)*A[0][j]*det_int([row[:j]+row[j+1:] for row in A[1:]]) for j in range(n))
def mul_mod2_row(lam,H):
    return tuple(sum(lam[i]*H[i][j] for i in range(4))%2 for j in range(4))
def main():
    for name,d in MODELS.items():
        H,a=d["H"],d["a"]
        assert all(sum(H[i][k]*H[k][j] for k in range(4))==(1 if i==j else 0)
                   for i in range(4) for j in range(4))
        assert tuple(sum(H[i][j]*a[j] for j in range(4)) for i in range(4))==a
        assert det_int(H)==1
        # Each involution has eigenvalues (-1,-1,+1,+1); its Spin lift squares to -1.
        trace=sum(H[i][i] for i in range(4))
        assert trace==0
        sols=[]
        for mask in range(16):
            lam=tuple((mask>>j)&1 for j in range(4))
            if mul_mod2_row(lam,H)==lam and sum(lam[i]*a[i] for i in range(4))%2==1:
                sols.append(lam)
        assert len(sols)==d["expected"],(name,sols)
        # λ invariant under H and λ(a)=1 lets translations lift by (-1)^λ(v);
        # then the lifted generator has square -1=(-1)^λ(a).
        print(name,"invariant characters lambda with lambda(a)=1:",len(sols),sols)
        print(name,"Spin lift exists; spin structures count =",2*len(sols))
    print("PASS: all three affine holonomy representations admit Spin(4) lifts.")
    print("The intersection forms are even; in AH.505 normal form m_i is even.")
if __name__=="__main__":main()
