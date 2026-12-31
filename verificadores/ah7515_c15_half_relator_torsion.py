#!/usr/bin/env python3
"""AH.7.515: explicit half-relator witnesses for 2-torsion in H1."""
MODELS={
 "M1":{
  "H":((-1,0,0,0),(0,-1,0,0),(2,0,1,0),(0,6,0,1)),
  "a":(0,0,1,0),
  "coeff":((1,0,0,0,0),(0,1,0,0,0)),
  "z":((-1,0,1,0,0),(0,-1,0,3,0)),
 },
 "M2":{
  "H":((-1,0,0,0),(0,1,0,2),(3,0,1,0),(0,0,0,-1)),
  "a":(0,1,0,0),
  "coeff":((0,0,0,1,0),),
  "z":((0,1,0,-1,0),),
 },
 "M3":{
  "H":((-1,0,0,0),(0,1,0,2),(3,0,1,1),(0,0,0,-1)),
  "a":(0,1,0,0),
  "coeff":((1,0,0,1,0),),
  "z":((-1,1,2,-1,0),),
 },
}
def relation_matrix(H,a):
    B=[[0]*5 for _ in range(5)]
    for i in range(4):
        for j in range(4):
            B[i][j]=H[i][j]-(1 if i==j else 0)
    for i in range(4): B[i][4]=-a[i]
    B[4][4]=2
    return B
def mv(B,c):
    return tuple(sum(B[i][j]*c[j] for j in range(5)) for i in range(5))
def main():
    for name,d in MODELS.items():
        B=relation_matrix(d["H"],d["a"])
        for c,z in zip(d["coeff"],d["z"]):
            rel=mv(B,c)
            assert rel==tuple(2*t for t in z),(name,rel,z)
            assert any(t%2 for t in z)
            print(name,": relation coefficients",c)
            print(name,": 1-chain torsion representative z =",z)
            print(name,": boundary witness ∂c = 2z =",rel)
        assert len(d["coeff"])==(2 if name=="M1" else 1)
    print("PASS: exact half-relator witnesses for the stated 2-torsion generators.")
    print("Scope: presentation-abelianization certificates; not yet cup evaluations")
    print("or a complete cellular chain model of the 4-manifold.")
if __name__=="__main__":main()
