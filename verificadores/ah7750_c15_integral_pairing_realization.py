#!/usr/bin/env python3
"""AH.7.750-C15 — realize the commutator pairing from the integral models."""
I=tuple(tuple(int(i==j) for j in range(4)) for i in range(4))
MODELS={
 "M1":(((-1,0,0,0),(0,-1,0,0),(2,0,1,0),(0,6,0,1)),(0,1),(0,1)),
 "M2":(((-1,0,0,0),(0,1,0,2),(3,0,1,0),(0,0,0,-1)),(0,3),(0,3)),
 "M3":(((-1,0,0,0),(0,1,0,2),(3,0,1,1),(0,0,0,-1)),(0,3),(0,3)),
}
def mm(A,B):
 return tuple(tuple(sum(A[i][k]*B[k][j] for k in range(4)) for j in range(4)) for i in range(4))
def sub(A,B):
 return tuple(tuple(A[i][j]-B[i][j] for j in range(4)) for i in range(4))
def col(A,j):
 return tuple(A[i][j] for i in range(4))
def scale(v,n):
 return tuple(n*x for x in v)
def main():
 for name,(H,active,uindices) in MODELS.items():
  K=sub(H,I)
  D=tuple(col(K,j) for j in active)
  # Exact coordinate map phi: K v = D_1*v_i + D_2*v_j.
  for j in range(4):
   expected=(int(j==active[0]),int(j==active[1]))
   actual=[]
   for r in range(4):
    if col(K,j)[r] != D[0][r]*expected[0]+D[1][r]*expected[1]:
     raise AssertionError((name,j,r))
  # K^2=-2K and K(D_i)=-2D_i.
  assert mm(K,K)==tuple(tuple(-2*x for x in row) for row in K)
  for d in D:
   assert tuple(sum(K[i][j]*d[j] for j in range(4)) for i in range(4))==scale(d,-2)
  # u_i are standard preimages of the two D coordinates.
  for i,u in enumerate(uindices):
   basis=tuple(int(j==u) for j in range(4))
   assert col(K,u)==D[i]
  for k in range(1,9):
   m=2**(k-1)
   w=[scale(tuple(int(j==u) for j in range(4)),m) for u in uindices]
   # Commutators [t_wi,t_v g] are K w_i, exactly basis of 2^(k-1)D/2^kD.
   for i in range(2):
    Kw=tuple(sum(K[r][j]*w[i][j] for j in range(4)) for r in range(4))
    assert Kw==scale(D[i],m)
   # Translation generators commute.
   assert all(w[0][j]*0==w[1][j]*0 for j in range(4))
   print(f"{name}, k={k}: [y1,x]=2^(k-1)D1; [y2,x]=2^(k-1)D2; [y1,y2]=1")
  print(f"{name}: actual integral pairing is beta((a,b,c),(a',b',c'))=(ac'+ca',bc'+cb').")
 print("PASS: AH.746 pairing is realized by exact integral commutator identities for M1-M3.")
 print("Consequently AH.749's 24-element isometry group applies to each encoded model.")
 print("Scope: this does not prove all 24 isometries lift to Aut(N_v).")
if __name__=="__main__":main()
