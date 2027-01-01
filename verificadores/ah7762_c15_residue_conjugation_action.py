#!/usr/bin/env python3
"""AH.7.762-C15 — induced conjugation on C0/Gamma(2) residue."""
import importlib.util
from pathlib import Path
from itertools import product, permutations, combinations

spec=importlib.util.spec_from_file_location(
 "ah751",Path(__file__).with_name("ah7751_c15_liftable_pairing_isometries.py"))
ah=importlib.util.module_from_spec(spec); spec.loader.exec_module(ah)

def mm(A,B):
 n=len(A); m=len(B[0])
 return tuple(tuple(sum(A[i][r]*B[r][j] for r in range(len(B)))%2
                    for j in range(m)) for i in range(n))
def add(A,B):
 return tuple(tuple((x+y)%2 for x,y in zip(r,s)) for r,s in zip(A,B))
def inv2(A):
 n=len(A); aug=[list(A[i])+[int(i==j) for j in range(n)] for i in range(n)]
 for c in range(n):
  p=next(i for i in range(c,n) if aug[i][c])
  aug[c],aug[p]=aug[p],aug[c]
  for i in range(n):
   if i!=c and aug[i][c]:
    aug[i]=[x^y for x,y in zip(aug[i],aug[c])]
 return tuple(tuple(row[n:]) for row in aug)
def block(B,F,U):
 return tuple(tuple((B if i<2 else ((0,0),(0,0)))[i if i<2 else 0][j]
                    if False else 0 for j in range(4)) for i in range(4))
def make_block(B,F,U):
 return tuple(tuple(
  (B[i][j] if i<2 and j<2 else
   F[i][j-2] if i<2 and j>=2 else
   U[i-2][j-2] if i>=2 and j>=2 else 0)
  for j in range(4)) for i in range(4))
def rankW(ws):
 nz=[w for w in ws if w!=(0,0)]
 if not nz:return 0
 w=nz[0]
 return 1 if all((w[0]*v[1]-w[1]*v[0])%2==0 for v in nz) else 2
def main():
 for name in ah.MODELS:
  for k in range(1,9):
   q=ah.split_data(name,k)
   qvals=[q((1,0,0)),q((0,1,0)),q((0,0,1))]
   W=[v[2:] for v in qvals]; rank=rankW(W)
   if rank==2:
    print(f"{name}, k={k}: C0/Gamma(2) trivial; induced residue action trivial.")
    continue
   # All residue elements of C0: U fixes W and F annihilates W.
   Us=[U for U in ah.GL2 if all(ah.mv(U,w)==w for w in W)]
   Fs=[]
   for bits in product(range(2),repeat=4):
    F=((bits[0],bits[1]),(bits[2],bits[3]))
    if all(ah.mv(F,w)==(0,0) for w in W): Fs.append(F)
   R=[make_block(((1,0),(0,1)),F,U) for U in Us for F in Fs]
   assert len(R)==8
   G=ah.liftable(name,k)
   actions=[]
   for A,B in G:
    centers=[]
    for U in ah.GL2:
     for bits in product(range(2),repeat=4):
      F=((bits[0],bits[1]),(bits[2],bits[3]))
      def C(z,U=U,F=F,B=B):
       t=z[:2];f=z[2:]
       bt=ah.mv(B,t);ff=ah.mv(F,f);uf=ah.mv(U,f)
       return (bt[0]^ff[0],bt[1]^ff[1],uf[0],uf[1])
      if all(q(ah.mv(A,u))==C(q(u)) for u in ah.VEC):
       centers.append(make_block(B,F,U))
    assert centers
    # Each admissible center lift induces a permutation of the eight residue elements.
    perms=set()
    for C in centers:
     Ci=inv2(C); perm=[]
     for X in R:
      Y=mm(mm(C,X),Ci)
      assert Y in R
      perm.append(R.index(Y))
     perms.add(tuple(perm))
    # Distinct lifts differ by C0; its residue is abelian, so the
    # induced conjugation on C0/Gamma(2) must be independent.
    assert len(perms)==1,(name,k,A,B,len(perms))
    actions.append(next(iter(perms)))
   image=set(actions)
   identity=tuple(range(8))
   assert identity in image
   compose=lambda a,b: tuple(a[b[i]] for i in range(8))
   assert all(compose(a,b) in image for a in image for b in image)
   orders={}
   for a in image:
    x=identity
    for n in range(1,13):
     x=compose(a,x)
     if x==identity:
      orders[n]=orders.get(n,0)+1
      break
   assert len(image)==6 and orders=={1:1,2:3,3:2},(name,k,len(image),orders)
   # The kernel of G -> S3 is the normal Klein four subgroup of S4.
   I3=((1,0,0),(0,1,0),(0,0,1)); I2=((1,0),(0,1))
   identity_pair=(I3,I2)
   kernel=[g for g,a in zip(G,actions) if a==identity]
   assert len(G)==24 and len(kernel)==4
   def mulg(g,h): return (mm(g[0],h[0]),mm(g[1],h[1]))
   assert all(mulg(x,x)==identity_pair for x in kernel)
   assert all(mulg(x,y)==mulg(y,x) for x in kernel for y in kernel)
   # Cohomology of S3 on the natural F2^2 module:
   # choose a 3-cycle; it has no nonzero fixed vector.
   order3=[a for a in image if a!=identity and
           compose(compose(a,a),a)==identity and a!=compose(a,a)]
   assert len(order3)==2
   c3=next(a for a in order3)
   assert all(c3[v]==v for v in range(8) if v!=e)==False
   # On the invariant natural plane, verify fixed space is zero.
   assert all(c3[v]!=v for v in plane if v!=e)
   # Since |C3|=3 is invertible on F2, H^q(C3,V)=0 for q>0;
   # since V^{C3}=0, LHS gives H^n(S3,V)=0 for every n>=0.
   assert len(plane)==4 and len({c3[v] for v in plane})==4
   def invg(g): return (inv2(g[0]),inv2(g[1]))
   assert all(mulg(mulg(g,x),invg(g)) in kernel for g in G for x in kernel)
   # Identify V4 with F2^2 and compute its conjugation representation.
   v4_basis=next((a,b) for a in kernel for b in kernel
                 if a!=identity_pair and b!=identity_pair and a!=b
                 and mulg(a,b) in kernel and mulg(a,b)!=identity_pair)
   v4_third=mulg(v4_basis[0],v4_basis[1])
   v4_coords={identity_pair:(0,0),v4_basis[0]:(1,0),
              v4_basis[1]:(0,1),v4_third:(1,1)}
   v4_action={}
   for g in G:
    gi=invg(g)
    cols=[]
    for b in v4_basis:
     image_b=mulg(mulg(g,b),gi)
     assert image_b in v4_coords
     cols.append(v4_coords[image_b])
    v4_action[g]=tuple(tuple(cols[j][i] for j in range(2)) for i in range(2))
   assert len({v4_action[g] for g in G})==6
   # Enumerate all linear maps f: V4 -> R and impose S4-equivariance.
   e0=R.index(make_block(((1,0),(0,1)),((0,0),(0,0)),((1,0),(0,1))))
   def radd(a,b): return R.index(mm(R[a],R[b]))
   equivariant_maps=[]
   for c1,c2 in product(range(8),repeat=2):
    def fmap(v):
     a,b=v
     out=e0
     if a: out=radd(out,c1)
     if b: out=radd(out,c2)
     return out
    good=True
    for g in G:
     M=v4_action[g]; act=actions[G.index(g)]
     for v in ((0,0),(1,0),(0,1),(1,1)):
      gv=((M[0][0]*v[0]+M[0][1]*v[1])%2,
          (M[1][0]*v[0]+M[1][1]*v[1])%2)
      if fmap(gv)!=act[fmap(v)]:
       good=False; break
     if not good: break
    if good: equivariant_maps.append((c1,c2))
   assert len(equivariant_maps)==2,(name,k,equivariant_maps)
   assert (e0,e0) in equivariant_maps
   # The unique nonzero map is an isomorphism onto the natural plane.
   nonzero=next((a,b) for a,b in equivariant_maps if (a,b)!=(e0,e0))
   assert len({e0,nonzero[0],nonzero[1],radd(nonzero[0],nonzero[1])})==4
   # The action homomorphism has exactly six fibers, each a coset of V4.
   fibers={}
   for g,a in zip(G,actions): fibers.setdefault(a,set()).add(g)
   assert len(fibers)==6 and all(len(F)==4 for F in fibers.values())
   for g,a in zip(G,actions):
    coset={mulg(g,x) for x in kernel}
    assert coset==fibers[a]
   assert set(fibers)==image
   # Enumerate complements H to V4 in G: |H|=6, H∩V4=1,
   # and the quotient map H -> G/V4 is bijective.
   complements_G=[]
   for tail in combinations([g for g in G if g!=identity_pair],5):
    Hsub={identity_pair,*tail}
    if any(mulg(a,b) not in Hsub for a in Hsub for b in Hsub):
     continue
    if len(Hsub.intersection(kernel))!=1: continue
    if len({actions[G.index(h)] for h in Hsub})!=6: continue
    complements_G.append(Hsub)
   assert len(complements_G)==4,(name,k,len(complements_G))
   # V4 acts transitively by conjugation on the four complements;
   # the stabilizer in V4 is trivial.
   def conj(g,h):
    return mulg(mulg(g,h),invg(g))
   v4_orbits=[]
   unseen=set(range(4))
   while unseen:
    i=min(unseen); Hsub=complements_G[i]
    orb=set()
    for v in kernel:
     conjugate={conj(v,h) for h in Hsub}
     assert conjugate in complements_G
     orb.add(complements_G.index(conjugate))
    v4_orbits.append(len(orb)); unseen-=orb
   assert v4_orbits==[4],(name,k,v4_orbits)
   for Hsub in complements_G:
    stabilizer=[v for v in kernel if {conj(v,h) for h in Hsub}==Hsub]
    assert stabilizer==[identity_pair]
   remaining=set(range(8)); orbit_sizes=[]
   while remaining:
    seed=min(remaining)
    orbit={a[seed] for a in image}
    orbit_sizes.append(len(orbit)); remaining-=orbit
   fixed={i for i in range(8) if all(a[i]==i for a in image)}
   assert len(fixed)==2
   # Enumerate invariant 2-dimensional subspaces (order-four subgroups)
   # complementary to the one-dimensional fixed subspace.
   e=R.index(make_block(((1,0),(0,1)),((0,0),(0,0)),((1,0),(0,1))))
   complements=[]
   for a in range(8):
    for b in range(a+1,8):
     H={e,a,b}
     ab=R.index(mm(R[a],R[b]))
     H.add(ab)
     if len(H)!=4 or not fixed.intersection(H)=={e}: continue
     if not all({perm[x] for x in H}==H for perm in image): continue
     complements.append(H)
   assert complements,(name,k,"no invariant complement to fixed line")
   # The induced S3 action on a complement is faithful, hence the natural
   # two-dimensional F2 representation (S3 ~= GL(2,F2)).
   H=complements[0]
   restricted={tuple(sorted(H).index(perm[x]) for x in sorted(H)) for perm in image}
   assert len(restricted)==6
   stable_lines={frozenset((e,x)) for x in range(8) if x!=e
                 and all(perm[x]==x for perm in image)}
   stable_planes=set()
   for a in range(8):
    for b in range(a+1,8):
     H0={e,a,b,R.index(mm(R[a],R[b]))}
     if len(H0)==4 and all({perm[x] for x in H0}==H0 for perm in image):
      stable_planes.add(frozenset(H0))
   assert stable_lines=={frozenset(fixed)}
   assert len(stable_planes)==1
   plane=set(next(iter(stable_planes)))
   assert fixed.intersection(plane)=={e}
   # Compute Aut(R) as permutations preserving its elementary-abelian
   # group law, then its centralizer of the S3 image.
   autos=[]
   others=[i for i in range(8) if i!=e]
   for tail in permutations(others):
    perm=(e,)+tail
    if all(perm[R.index(mm(R[a],R[b]))]==R.index(mm(R[perm[a]],R[perm[b]]))
           for a in range(8) for b in range(8)):
     autos.append(perm)
   assert len(autos)==168
   centralizer=[p0 for p0 in autos
                if all(p0[a[i]]==a[p0[i]] for a in image for i in range(8))]
   assert len(centralizer)==1,(name,k,len(centralizer))
   # Normalizer: p^-1 S3 p = S3 as permutation groups on R.
   def pinv(p0):
    z=[0]*8
    for i,j in enumerate(p0): z[j]=i
    return tuple(z)
   normalizer=[]
   for p0 in autos:
    pi=pinv(p0)
    conjugate={tuple(p0[a[pi[i]]] for i in range(8)) for a in image}
    if conjugate==image: normalizer.append(p0)
   assert len(normalizer)==6,(name,k,len(normalizer))
   assert set(normalizer)==set(image)
   # Automorphisms preserving the unique invariant line and plane.
   stabilizer=[]
   for p0 in autos:
    if {p0[x] for x in fixed}==fixed and {p0[x] for x in plane}==plane:
     stabilizer.append(p0)
   assert len(stabilizer)==6 and set(stabilizer)==set(normalizer)
   # The normalizer action by conjugation on the residual S3 image
   # is the full automorphism group of S3 (order six).
   conjugation_maps=set()
   for p0 in normalizer:
    pi=pinv(p0)
    conjugation_maps.add(tuple(
     tuple(p0[a[pi[i]]] for i in range(8)) for a in sorted(image)))
   assert len(conjugation_maps)==6
   # Enumerate every linear endomorphism (including singular maps)
   # and its commutant/idempotents, not just invertible automorphisms.
   basis=None
   for b0,b1,b2 in product(range(8),repeat=3):
    if e in (b0,b1,b2) or len({b0,b1,b2})<3: continue
    generated={e,b0,b1,b2,
               R.index(mm(R[b0],R[b1])),
               R.index(mm(R[b0],R[b2])),
               R.index(mm(R[b1],R[b2])),
               R.index(mm(mm(R[b0],R[b1]),R[b2]))}
    if len(generated)==8:
     basis=(b0,b1,b2); break
   assert basis is not None
   coord={}
   for bits in range(8):
    x=e
    for j in range(3):
     if (bits>>j)&1: x=R.index(mm(R[x],R[basis[j]]))
    coord[x]=bits
   assert len(coord)==8
   endos=[]
   for cols in product(range(8),repeat=3):
    images=[]
    for x in R:
     bits=coord[R.index(x)]
     y=e
     for j in range(3):
      if (bits>>j)&1: y=R.index(mm(R[y],R[cols[j]]))
     images.append(y)
    endos.append(tuple(images))
   commutant=[T for T in endos
              if all(T[a[i]]==a[T[i]] for a in image for i in range(8))]
   assert len(commutant)==4,(name,k,len(commutant))
   invertible_commutant=[T for T in commutant if len(set(T))==8]
   assert invertible_commutant==[tuple(range(8))]
   def compose_perm(a,b): return tuple(a[b[i]] for i in range(8))
   idempotents=[T for T in commutant if compose_perm(T,T)==T]
   assert len(idempotents)==4
   # Directly verify the two block-preserving automorphism factors:
   # GL(1,2) x GL(2,2), of order 1*6.
   assert len(stabilizer)==len(normalizer)==6
   ranks=sorted(len({T[i] for i in range(8)}) for T in idempotents)
   assert ranks==[1,2,4,8],(name,k,ranks)
   # The two nontrivial idempotents are exactly the projections
   # onto the unique invariant line and plane.
   projections=[]
   for T in idempotents:
    imT={T[i] for i in range(8)}
    if len(imT) in (2,4): projections.append((T,imT))
   assert len(projections)==2
   assert {len(imT) for _,imT in projections}=={2,4}
   assert all({T[x] for x in range(8) if x in fixed}=={e}
              for T,_ in projections if len(_)==4)
   print(f"{name}, k={k}: |G|=24; image S3; kernel V4; "
         f"End_S3(R) order 4; idempotents 4 (ranks 0,1,2,3); "
         f"Aut(R)=GL(3,2) order 168; block stabilizer 6; "
         f"centralizer 1; normalizer 6; Aut(S3) induced order 6.")
 print("PASS: conjugation on C0/Gamma(2) is well-defined and exhaustively checked.")
 print("No conclusion is drawn about conjugation on the infinite subgroup Gamma(2).")
if __name__=="__main__": main()
