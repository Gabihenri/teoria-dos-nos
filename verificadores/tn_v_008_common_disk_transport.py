#!/usr/bin/env python3
"""AH.7.833: exact transport of TN-V-008 strand polylines to a common PL disk.

Each source segment is split at every radial edge of the collar fan it meets.
Every resulting subsegment lies in one fan triangle and is mapped affinely
to the corresponding triangle of the common model disk. All calculations
use Fraction. This certifies the transported PL polylines and their crossing
data, not an isotopy between them.
"""
from fractions import Fraction as Q
from pathlib import Path
import re
import xml.etree.ElementTree as ET

ROOT = Path(__file__).resolve().parents[1]
SVG = ROOT / "diagramas" / "reidemeister-III.svg"
LABELS = ("A", "B", "C")
POLYGONS = {
    "before": (
        (560,430),(650,450),(680,350),(650,260),(600,275),
        (650,180),(650,120),(600,165),(500,80),(200,80),
        (70,100),(120,190),(120,250),(120,430),(70,500),
        (200,600),(500,600),(520,500),
    ),
    "after": (
        (1400,470),(1500,500),(1520,400),(1500,350),(1400,370),
        (1500,250),(1500,120),(1400,155),(1300,80),(1000,80),
        (870,100),(920,190),(920,370),(920,430),(870,520),
        (1000,620),(1300,620),(1360,540),
    ),
}
CENTERS = {"before": (560,290), "after": (1380,375)}
MODEL = (
    (100,0),(94,-34),(77,-64),(50,-87),(17,-98),(-17,-98),
    (-50,-87),(-77,-64),(-94,-34),(-100,0),(-94,34),(-77,64),
    (-50,87),(-17,98),(17,98),(50,87),(77,64),(94,34),
)
MARKED = {"R_B":0,"R_A":4,"R_C":7,"L_B":11,"L_A":12,"L_C":13}


def sub(a,b): return (a[0]-b[0],a[1]-b[1])
def add(a,b): return (a[0]+b[0],a[1]+b[1])
def mul(s,a): return (s*a[0],s*a[1])
def det(a,b): return a[0]*b[1]-a[1]*b[0]


def parse_path(root, element_id):
    node=root.find(f".//*[@id='{element_id}']")
    assert node is not None, element_id
    tok=re.findall(r"[ML]|-?\d+(?:\.\d+)?",node.attrib["d"])
    out=[]; i=0
    while i<len(tok):
        assert tok[i] in ("M","L")
        out.append((Q(tok[i+1]),Q(tok[i+2]))); i+=3
    return tuple(out)


def segment_ray_parameter(p,q,o,v):
    # p+t(q-p) = o+s(v-o)
    d=sub(q,p); r=sub(v,o); rhs=sub(o,p)
    den=det(d,r)
    if den == 0:
        return None
    t=Q(det(rhs,r),den)
    s=Q(det(rhs,d),den)
    if 0 <= t <= 1 and 0 <= s <= 1:
        return t
    return None


def barycentric_in_fan(point, center, a, b):
    u=sub(a,center); v=sub(b,center); z=sub(point,center)
    den=det(u,v)
    alpha=Q(det(z,v),den)
    beta=Q(det(u,z),den)
    assert alpha >= 0 and beta >= 0 and alpha+beta <= 1, (
        "point not in selected fan triangle", point, alpha, beta
    )
    return alpha,beta


def map_point(point, poly, center, model):
    n=len(poly)
    for i in range(n):
        j=(i+1)%n
        alpha_beta=None
        try:
            alpha_beta=barycentric_in_fan(point,center,poly[i],poly[j])
        except AssertionError:
            continue
        alpha,beta=alpha_beta
        return add(mul(alpha,model[i]),mul(beta,model[j]))
    raise AssertionError(("point not covered by fan",point))


def transport_path(path, poly, center, model):
    output=[]
    for p,q in zip(path,path[1:]):
        ts={Q(0),Q(1)}
        for vertex in poly:
            t=segment_ray_parameter(p,q,center,vertex)
            if t is not None: ts.add(t)
        ordered=sorted(ts)
        for k,t in enumerate(ordered):
            point=add(p,mul(t,sub(q,p)))
            mapped=map_point(point,poly,center,model)
            if not output or output[-1] != mapped:
                output.append(mapped)
    return tuple(output)


def orient(a,b,c): return det(sub(b,a),sub(c,a))


def segment_intersection(p,p2,q,q2):
    r=sub(p2,p); s=sub(q2,q); den=det(r,s)
    if den == 0: return None
    t=Q(det(sub(q,p),s),den); u=Q(det(sub(q,p),r),den)
    if 0 <= t <= 1 and 0 <= u <= 1:
        return add(p,mul(t,r)),t,u
    return None


def crossings(paths, pair):
    a,b=pair
    found=[]
    for i,(p,p2) in enumerate(zip(paths[a],paths[a][1:])):
        for j,(q,q2) in enumerate(zip(paths[b],paths[b][1:])):
            hit=segment_intersection(p,p2,q,q2)
            if hit is not None:
                point,t,u=hit
                # Include endpoint hits: a crossing may coincide with a
                # fan-subdivision vertex. Deduplicate by exact point below.
                found.append((point,i,j))
    # Deduplicate a crossing represented at a shared polyline vertex.
    unique={}
    for point,i,j in found: unique[point]=(i,j)
    return tuple(sorted(unique))


def main():
    root=ET.parse(SVG).getroot()
    model=tuple((Q(x),Q(y)) for x,y in MODEL)
    for panel in ("before","after"):
        poly=tuple((Q(x),Q(y)) for x,y in POLYGONS[panel])
        center=tuple(Q(x) for x in CENTERS[panel])
        paths={name:parse_path(root,f"riii-{panel}-{name}") for name in LABELS}
        transported={name:transport_path(path,poly,center,model)
                     for name,path in paths.items()}
        for name,path in transported.items():
            assert path[0] == model[MARKED[f"L_{name}"]]
            assert path[-1] == model[MARKED[f"R_{name}"]]
            print(panel,name,"transported vertices:",path)
        pair_data={}
        for pair in (("A","B"),("A","C"),("B","C")):
            pts=crossings(transported,pair)
            assert len(pts)==1,(panel,pair,pts)
            pair_data["".join(pair)]=pts[0]
        print(panel,"unique pairwise crossings in model disk:",pair_data)

    print("AH.7.833 exact transport to common PL disk: PASS")
    print("All six paths are represented in one common model disk.")
    print("Each pair has exactly one crossing in each transported panel.")
    print("This is not an isotopy: intermediate-time crossing control")
    print("and a relative-boundary deformation remain unproved.")


if __name__=="__main__":
    main()
