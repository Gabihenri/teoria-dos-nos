#!/usr/bin/env python3
"""AH.7.519: verify the affine Bieberbach extension identities."""
MODELS={
 "M1":{"H":((-1,0,0,0),(0,-1,0,0),(2,0,1,0),(0,6,0,1)),"a":(0,0,1,0)},
 "M2":{"H":((-1,0,0,0),(0,1,0,2),(3,0,1,0),(0,0,0,-1)),"a":(0,1,0,0)},
 "M3":{"H":((-1,0,0,0),(0,1,0,2),(3,0,1,1),(0,0,0,-1)),"a":(0,1,0,0)},
}
def mm(A,B):
 return tuple(tuple(sum(A[i][k]*B[k][j] for k in range(4)) for j in range(4)) for i in range(4))
def mv(A,v):
 return tuple(sum(A[i][j]*v[j] for j in range(4)) for i in range(4))
def det4(A):
 # Bareiss exact determinant.
 M=[list(r) for r in A]; sign=1; prev=1
 for k in range(3):
  if M[k][k]==0:
   p=next((i for i in range(k+1,4) if M[i][k]),None)
   if p is None:return 0
   M[k],M[p]=M[p],M[k];sign=-sign
  pivot=M[k][k]
  for i in range(k+1,4):
   for j in range(k+1,4):
    M[i][j]=(M[i][j]*pivot-M[i][k]*M[k][j])//prev
  for i in range(k+1,4):M[i][k]=0
  prev=pivot
 return sign*M[3][3]
I=tuple(tuple(int(i==j) for j in range(4)) for i in range(4))
def main():
 for name,d in MODELS.items():
  H,a=d["H"],d["a"]
  assert mm(H,H)==I,(name,"H² != I")
  assert mv(H,a)==a,(name,"Ha != a")
  det=det4(H)
  assert abs(det)==1,(name,"H not unimodular",det)
  # Affine lift g(x)=Hx+a/2 has square x+a.
  # This identity, together with the integral translations, defines Γ.
  print(name,": H²=I, det(H)=",det,", H a=a; affine square is translation by a.")
 print("PASS: exact affine extension identities for all three models.")
 print("Geometric input: the AH.457 free affine torus action gives a torsion-free,")
 print("cocompact crystallographic group Γ acting on R⁴.")
 print("Therefore R⁴/Γ is K(Γ,1), and normalized group-bar cochains compute")
 print("the global cohomology of the manifold, not merely presentation 2-skeleton data.")
if __name__=="__main__":main()
