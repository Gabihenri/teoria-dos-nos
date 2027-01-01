#!/usr/bin/env python3
"""AH.7.800-C15: exact arithmetic reduction of the D8 free-center relation."""
from itertools import product
T=((1,0),(1,1));I=((1,0),(0,1))
def det(A):return A[0][0]*A[1][1]-A[0][1]*A[1][0]
def mm(A,B):return tuple(tuple(sum(A[i][r]*B[r][j] for r in range(2)) for j in range(2)) for i in range(2))
def inv(A):
 d=det(A);assert abs(d)==1
 return ((A[1][1]//d,-A[0][1]//d),(-A[1][0]//d,A[0][0]//d))
def mod2(A):return tuple(tuple(x%2 for x in row) for row in A)
def involution_form(X):
 a,b=X[0];c,d=X[1]
 return X==I or X==((-1,0),(0,-1)) or (d==-a and a*a+b*c==1)
def main():
 mats=[]
 for a,b,c,d in product(range(-8,9),repeat=4):
  X=((a,b),(c,d))
  if abs(det(X))==1 and mod2(X)==I:
   mats.append(X)
   assert mm(X,X)==I if involution_form(X) else mm(X,X)!=I
 involutions=[X for X in mats if mm(X,X)==I]
 assert all(involution_form(X) for X in involutions)
 assert all(mod2(X)==I for X in involutions)
 assert ((3,2),(-4,-3)) in involutions
 assert ((-3,2),(-4,3)) in involutions
 # For U_r in the required coset and any X in Gamma(2) with X^2=I,
 # U_s=X U_r^{-1} is integral, in the same coset, and
 # (U_s U_r)^2=X^2=I. Conversely every pair satisfying the
 # free-block relation gives X=U_s U_r in this set.
 tested=0
 for a,b,c,d in product(range(-3,4),repeat=4):
  Ur=((a,b),(c,d))
  if abs(det(Ur))!=1 or mod2(Ur)!=T:continue
  for X in involutions:
   Us=mm(X,inv(Ur))
   assert abs(det(Us))==1 and mod2(Us)==T
   assert mm(mm(Us,Ur),mm(Us,Ur))==I
   tested+=1
 # explicit unbounded witness: U_r=T, X reflection with entries 3,-4,
 # U_s=X*T^{-1}, all integral and congruent to T mod2.
 X=((3,2),(-4,-3));Ur=T;Us=mm(X,inv(Ur))
 assert mod2(Us)==T and mm(mm(Us,Ur),mm(Us,Ur))==I
 print(f"Gamma(2) matrices in [-8,8]: {len(mats)}; involutions: {len(involutions)}.")
 print(f"Verified {tested} pairs via U_s=X U_r^-1, X^2=I, for U_r in [-3,3].")
 print(f"Explicit reflection outside the AH.796 window: X={X}, U_r={Ur}, U_s={Us}.")
 print("THEOREM: the free-center block equation is exactly X=U_s U_r in GL(2,Z), X^2=I, X≡I (mod 2).")
 print("Equivalent arithmetic form: X=I, X=-I, or X=[[a,b],[c,-a]] with a odd, b,c even, a^2+bc=1.")
 print("LIMIT: the remaining finite central blocks and six twist parameters must still satisfy the full D8 relation.")
if __name__=="__main__":main()
