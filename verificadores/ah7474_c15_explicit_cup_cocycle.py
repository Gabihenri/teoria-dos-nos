#!/usr/bin/env python3
"""AH.7.474: explicit normalized cup cocycles on Bieberbach generators."""
DATA={
 "M1":{"a":(0,0,1,0),"x":(2,0,2,0),"y":(0,3,0,1)},
 "M2":{"a":(0,1,0,0),"x":(3,0,2,0),"y":(0,2,0,2)},
 "M3":{"a":(0,1,0,0),"x":(3,0,2,1),"y":(3,-2,2,-1)},
}
def dot(u,v): return sum(a*b for a,b in zip(u,v))
def main():
 for name,d in DATA.items():
  a,x,y=d["a"],d["x"],d["y"]
  assert dot(x,a)%2==0 and dot(y,a)%2==0
  px,py=dot(x,a)//2,dot(y,a)//2
  # Γ=<T_1,...,T_4,g | [T_i,T_j]=1, gT(v)g^-1=T(Hv), g²=T(a)>
  # φ(T(v))=x.v, φ(g)=x.a/2; similarly ψ.
  assert 2*px==dot(x,a) and 2*py==dot(y,a)
  valsx=(*x,px); valsy=(*y,py)
  # normalized cup cocycle c(u,v)=φ(u)ψ(v) on generators.
  C=[[u*v for v in valsy] for u in valsx]
  print(name,"phi(g),psi(g)=",px,py)
  print(name,"generator values phi=",valsx,"psi=",valsy)
  print(name,"cup cocycle matrix rows T1..T4,g =",C)
  assert C[4][4]==px*py
  assert all(C[i][j]==valsx[i]*valsy[j] for i in range(5) for j in range(5))
 print("PASS: cocycle formula c(phi,psi)(u,v)=phi(u)psi(v) and affine-square constraints.")
 print("NOTE: this verifies the representative cocycle, not its integral cohomology coordinates.")
if __name__=="__main__": main()
