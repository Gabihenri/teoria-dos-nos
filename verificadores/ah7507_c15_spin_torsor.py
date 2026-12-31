#!/usr/bin/env python3
"""AH.7.507: classify the H1(F2)-torsor of Spin lifts for the three affine models."""
MODELS={
 "M1":{"H":((-1,0,0,0),(0,-1,0,0),(2,0,1,0),(0,6,0,1)),"a":(0,0,1,0),"spin_lambda":8,"h1_dim":4},
 "M2":{"H":((-1,0,0,0),(0,1,0,2),(3,0,1,0),(0,0,0,-1)),"a":(0,1,0,0),"spin_lambda":4,"h1_dim":3},
 "M3":{"H":((-1,0,0,0),(0,1,0,2),(3,0,1,1),(0,0,0,-1)),"a":(0,1,0,0),"spin_lambda":4,"h1_dim":3},
}
def row_action(lam,H):
    return tuple(sum(lam[i]*H[i][j] for i in range(4))%2 for j in range(4))
def dot(lam,a):return sum(x*y for x,y in zip(lam,a))%2
def chars(H,a,parity):
    return [tuple((mask>>j)&1 for j in range(4))
            for mask in range(16)
            if row_action(tuple((mask>>j)&1 for j in range(4)),H)==tuple((mask>>j)&1 for j in range(4))
            and dot(tuple((mask>>j)&1 for j in range(4)),a)==parity]
def add(x,y):return tuple((a+b)%2 for a,b in zip(x,y))
def main():
    for name,d in MODELS.items():
        H,a=d["H"],d["a"]
        spin_lams=chars(H,a,1)
        h1_lams=chars(H,a,0)
        assert len(spin_lams)==d["spin_lambda"]
        assert len(h1_lams)*2==2**d["h1_dim"]
        assert len(spin_lams)*2==2**d["h1_dim"]
        # The difference of two admissible Spin-lift translation characters
        # has lambda(a)=0; conversely adding any such character preserves λ(a)=1.
        for l in spin_lams:
            for mu in h1_lams:
                assert add(l,mu) in spin_lams
        # Since the sets are affine cosets of the same kernel, the action is free/transitive.
        assert len({add(spin_lams[0],mu) for mu in h1_lams})==len(spin_lams)
        print(name,"Spin translation lifts =",len(spin_lams),
              "H1(F2) characters =",2*len(h1_lams),
              "H1 dimension =",d["h1_dim"],
              "Spin structures =",2*len(spin_lams))
        print(name,"translation character kernel basis count =",len(h1_lams),
              "; affine action is free and transitive.")
    print("PASS: Spin structures form an H1(M;F2)-torsor in all three models.")
if __name__=="__main__":main()
