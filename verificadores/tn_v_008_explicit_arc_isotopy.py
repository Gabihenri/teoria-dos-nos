#!/usr/bin/env python3
"""AH.7.885: explicit PL isotopy between each SVG arc and its normal-form PL arc."""
from pathlib import Path
import importlib.util
import sympy as sp

ROOT=Path(__file__).resolve().parents[1]
BRIDGE=ROOT/"verificadores"/"tn_v_008_normal_form_endpoint_bridge.py"
spec=importlib.util.spec_from_file_location("bridge",BRIDGE)
bridge=importlib.util.module_from_spec(spec);spec.loader.exec_module(bridge)
comb=bridge.comb

def simp(p): return tuple(sp.simplify(x) for x in p)
def sub(a,b): return simp((a[0]-b[0],a[1]-b[1]))
def add(a,b): return simp((a[0]+b[0],a[1]+b[1]))
def mul(t,a): return simp((t*a[0],t*a[1]))
def det(a,b): return sp.simplify(a[0]*b[1]-a[1]*b[0])
def orient(a,b,c): return det(sub(b,a),sub(c,a))

def sign(v):
    v=sp.simplify(v)
    if v==0:return 0
    if v.is_positive:return 1
    if v.is_negative:return -1
    z=sp.sign(v)
    if z in (-1,1):return int(z)
    raise AssertionError(("undecided exact sign",v))

def resample(path,n):
    m=len(path)-1
    out=[]
    for k in range(n+1):
        r=sp.Rational(k*m,n)
        if k==n: out.append(simp(path[-1]));continue
        i=int(sp.floor(r));u=sp.simplify(r-i)
        out.append(add(path[i],mul(u,sub(path[i+1],path[i]))))
    return tuple(out)

def common_refinement(a,b):
    """Subdivide both polygonal arcs at the union of their exact vertex parameters."""
    ma=len(a)-1;mb=len(b)-1
    knots=sorted({sp.Rational(i,ma) for i in range(ma+1)} |
                 {sp.Rational(j,mb) for j in range(mb+1)})
    def at(path,m,t):
        if t==1:return simp(path[-1])
        scaled=sp.simplify(t*m);i=int(sp.floor(scaled));u=sp.simplify(scaled-i)
        return add(path[i],mul(u,sub(path[i+1],path[i])))
    return tuple(at(a,ma,t) for t in knots),tuple(at(b,mb,t) for t in knots)

def seg_hit(p,q,r,s):
    u=sub(q,p);v=sub(s,r);den=det(u,v);w=sub(r,p)
    if den==0:
        if det(w,u)!=0:return "disjoint"
        return "collinear"
    a=sp.simplify(det(w,v)/den);b=sp.simplify(det(w,u)/den)
    if 0<=a<=1 and 0<=b<=1:return "point"
    return "disjoint"

def dot(a,b): return sp.simplify(a[0]*b[0]+a[1]*b[1])

def assert_simple_arc(path,where):
    """Certify that a polygonal arc has no zero edges or self-intersections."""
    assert len(path)>=2,(where,"arc has fewer than two vertices")
    for i,(p,q) in enumerate(zip(path,path[1:])):
        assert p!=q,(where,"zero-length edge",i)
        for j in range(i+1,len(path)-1):
            r,s=path[j],path[j+1]
            kind=seg_hit(p,q,r,s)
            if j==i+1:
                assert q==r,(where,"nonconsecutive endpoint data",i,j)
                if kind=="collinear":
                    # Collinear consecutive edges are allowed only when the
                    # arc continues forward; a reversal creates overlap.
                    assert dot(sub(q,p),sub(s,r))>0,(where,"backtracking adjacent edges",i,j)
                else:
                    assert kind=="point",(where,"adjacent edges do not meet at their vertex",i,j,kind)
            else:
                if kind=="collinear":
                    # seg_hit reports parallel collinearity even when the
                    # closed segments are separated. Project to a nonconstant
                    # coordinate and distinguish separation from overlap/touch.
                    axis=0 if p[0]!=q[0] else 1
                    a0,a1=sorted((p[axis],q[axis]))
                    b0,b1=sorted((r[axis],s[axis]))
                    assert a1<b0 or b1<a0,(where,"collinear self-overlap or touch",i,j)
                else:
                    assert kind=="disjoint",(where,"self-intersection",i,j,kind)

def simplify_boundary(poly,records):
    active=list(range(len(poly)))
    changed=True
    while changed:
        changed=False
        for k,idx in enumerate(active):
            if idx in (0, records["q_index"]):continue
            p=poly[active[k-1]];q=poly[idx];r=poly[active[(k+1)%len(active)]]
            if orient(p,q,r)==0:
                v=sub(q,p);w=sub(q,r)
                if sp.simplify(v[0]*w[0]+v[1]*w[1])<=0:
                    active.pop(k);changed=True;break
    return active

def point_in_closed_triangle(p,a,b,c,sgn):
    vals=(sign(orient(a,b,p)),sign(orient(b,c,p)),sign(orient(c,a,p)))
    return all(v==0 or v==sgn for v in vals)

def ear_triangulation(poly,active):
    area=sum((poly[active[i]][0]*poly[active[(i+1)%len(active)]][1]
             -poly[active[(i+1)%len(active)]][0]*poly[active[i]][1])
             for i in range(len(active)))
    winding=sign(area)
    assert winding!=0
    work=active[:];triangles=[]
    while len(work)>3:
        ear=None
        for k,idx in enumerate(work):
            prev=work[k-1];nxt=work[(k+1)%len(work)]
            a,b,c=poly[prev],poly[idx],poly[nxt]
            if sign(orient(a,b,c))!=winding:continue
            blocked=False
            for other in work:
                if other in (prev,idx,nxt):continue
                if point_in_closed_triangle(poly[other],a,b,c,winding):
                    blocked=True;break
            if not blocked:
                ear=(k,(prev,idx,nxt));break
        assert ear is not None,("ear clipping stalled",work)
        k,tri=ear;triangles.append(tri);work.pop(k)
    assert sign(orient(poly[work[0]],poly[work[1]],poly[work[2]]))==winding
    triangles.append(tuple(work))
    assert len(triangles)==len(active)-2
    return triangles,winding

def circle_chain(m,lower=False):
    pts=[]
    for i in range(m+1):
        if i==0: p=(sp.Integer(-1),sp.Integer(0))
        elif i==m:p=(sp.Integer(1),sp.Integer(0))
        else:
            u=sp.Rational(m-i,i)
            den=1+u*u
            p=((1-u*u)/den,(-1 if lower else 1)*2*u/den)
        pts.append(simp(p))
    assert all(pts[i][0]<pts[i+1][0] for i in range(m))
    return tuple(pts)

def reference_boundary(source_simp,target_simp,records):
    # Each boundary vertex is sent to a strictly convex rational circle chain.
    top=circle_chain(len(source_simp)-1,False)
    bottom=circle_chain(len(target_simp)-1,True)
    coords={}
    for k,idx in enumerate(source_simp):coords[idx]=top[k]
    for k,idx in enumerate(target_simp):coords[idx]=bottom[k]
    assert coords[source_simp[0]]==coords[target_simp[0]]==(-1,0)
    assert coords[source_simp[-1]]==coords[target_simp[-1]]==(1,0)
    return coords,top,bottom

def verify_convex_reference(poly):
    signs=[sign(orient(poly[i-1],poly[i],poly[(i+1)%len(poly)])) for i in range(len(poly))]
    assert all(v==signs[0] and v!=0 for v in signs),signs

def main():
    states=comb.inv.states_on_common_disk()
    src=tuple((sp.Rational(x),sp.Rational(y)) for x,y in bridge.transport.MODEL)
    tgt=bridge.target_boundary(src)
    total_triangles=0
    for panel in ("before","after"):
        targets=bridge.target_paths(panel)
        for name in ("A","B","C"):
            source=tuple(simp(p) for p in states[panel][name])
            target=tuple(simp(p) for p in bridge.split_map_path(targets[name],src,tgt))
            S,T=common_refinement(source,target)
            n=len(S)-1
            assert len(T)-1==n
            assert S[0]==T[0] and S[-1]==T[-1],(panel,name,"endpoint mismatch")
            assert_simple_arc(S,(panel,name,"source arc"))
            assert_simple_arc(T,(panel,name,"target arc"))
            # The two arcs must have disjoint interiors and no collinear overlap.
            hits=set();collinear=[]
            for i,(p,q) in enumerate(zip(S,S[1:])):
                for j,(r,u) in enumerate(zip(T,T[1:])):
                    kind=seg_hit(p,q,r,u)
                    if kind=="point":
                        # Store exact intersection point by solving the two lines.
                        d=sub(q,p);v=sub(u,r);w=sub(r,p);den=det(d,v)
                        a=sp.simplify(det(w,v)/den);hits.add(add(p,mul(a,d)))
                    elif kind=="collinear":collinear.append((i,j))
            assert not collinear,(panel,name,"collinear overlap",collinear)
            assert hits=={S[0],S[-1]},(panel,name,"interior source-target intersection",hits)
            # Boundary of the lens: source P->Q, then target Q->P.
            lens_poly=list(S)+list(reversed(T[1:-1]))
            records={"q_index":n}
            active=simplify_boundary(lens_poly,records)
            assert 0 in active and n in active
            triangles,winding=ear_triangulation(lens_poly,active)
            # Recover source and target boundary vertices after collinear reduction.
            source_simp=sorted([i for i in active if i<=n])
            target_simp=sorted([0,n]+[i for i in active if i>n],
                               key=lambda idx: 0 if idx==0 else (n if idx==n else 2*n-idx))
            # For target records, polygon index n+(n-i), so parameter i=2*n-index.
            target_simp=sorted(set(target_simp),key=lambda idx: 0 if idx==0 else (n if idx==n else 2*n-idx))
            assert source_simp[0]==target_simp[0]==0
            assert source_simp[-1]==target_simp[-1]==n
            refcoords,top,bottom=reference_boundary(source_simp,target_simp,records)
            refpoly=[refcoords[i] for i in active]
            verify_convex_reference(refpoly)
            # Every abstract triangle is nondegenerate in both realizations.
            phys_signs=[];ref_signs=[];ratios=[]
            for tri in triangles:
                ap,bp,cp=(lens_poly[i] for i in tri)
                ar,br,cr=(refcoords[i] for i in tri)
                dp=orient(ap,bp,cp);dr=orient(ar,br,cr)
                assert dp!=0 and dr!=0,(panel,name,tri,dp,dr)
                phys_signs.append(sign(dp));ref_signs.append(sign(dr))
                ratios.append(sp.simplify(dp/dr))
            assert len(set(phys_signs))==1 and len(set(ref_signs))==1
            assert all(r!=0 for r in ratios)
            # The physical triangulation and the convex reference triangulation
            # share the same abstract noncrossing diagonal pattern. The
            # trianglewise affine map is therefore a PL disk homeomorphism.
            total_triangles+=len(triangles)
            print(panel,name,"lens boundary vertices",len(active),
                  "triangles",len(triangles),
                  "source-chain vertices",len(source_simp),
                  "target-chain vertices",len(target_simp),
                  "triangle-map determinant signs",set(signs for signs in phys_signs),
                  set(signs for signs in ref_signs))
            print(panel,name,"explicit isotopy: H composed with the x-graph family between upper and lower reference chains.")
    print("AH.7.885 explicit PL arc isotopy: PASS")
    print("For all six strand-panel pairs, source and target arcs meet only at their two marked endpoints.")
    print("Their union is a simple polygonal lens, triangulated exactly by ear clipping.")
    print("The same triangulation on a strictly convex rational reference polygon defines a piecewise-affine disk homeomorphism H.")
    print("In the reference polygon, gamma_s(x)=(x,(1-s)u(x)+s*l(x)) is an x-monotone PL graph between upper/lower boundary chains.")
    print("H(gamma_s) is an explicit PL isotopy from the source arc to the target arc, fixing both endpoints.")
    print("This is an arc isotopy certificate; ambient extension remains by the standard isotopy-extension theorem in disjoint height slabs.")
    print("Total exact lens triangles:",total_triangles)

if __name__=="__main__":main()
