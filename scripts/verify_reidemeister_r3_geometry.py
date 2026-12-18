"""Exact rational-coordinate certificate for a braid-form Reidemeister III move.

Three oriented polygonal strands have the same marked endpoints and fixed
exterior extensions. Each pair crosses exactly once before and after; the
same strand is over at each labelled pair, and oriented determinant signs
are preserved. This certifies the local R3 diagram pattern, not an isotopy
movie or arbitrary tangle equivalence.
"""
from __future__ import annotations

from dataclasses import dataclass
from fractions import Fraction
from itertools import combinations
from typing import TypeAlias

Q: TypeAlias = Fraction
Point: TypeAlias = tuple[Q, Q]
Path: TypeAlias = tuple[Point, ...]
Pair: TypeAlias = tuple[str, str]


@dataclass(frozen=True)
class R3BraidCertificate:
    disk: tuple[Q, Q, Q, Q]  # xmin, ymin, xmax, ymax
    before: tuple[tuple[str, Path], ...]
    after: tuple[tuple[str, Path], ...]
    exterior_before: tuple[tuple[str, tuple[Path, ...]], ...]
    exterior_after: tuple[tuple[str, tuple[Path, ...]], ...]
    over_pairs: tuple[tuple[Pair, str], ...]


def _cross(a: Point, b: Point, c: Point) -> Q:
    return (b[0]-a[0])*(c[1]-a[1])-(b[1]-a[1])*(c[0]-a[0])


def _on(a: Point, b: Point, p: Point) -> bool:
    return (_cross(a,b,p)==0 and min(a[0],b[0])<=p[0]<=max(a[0],b[0])
            and min(a[1],b[1])<=p[1]<=max(a[1],b[1]))


def _kind(a: Point,b: Point,c: Point,d: Point) -> str:
    o1,o2,o3,o4=_cross(a,b,c),_cross(a,b,d),_cross(c,d,a),_cross(c,d,b)
    if o1*o2<0 and o3*o4<0:
        return "proper"
    if ((o1==0 and _on(a,b,c)) or (o2==0 and _on(a,b,d))
        or (o3==0 and _on(c,d,a)) or (o4==0 and _on(c,d,b))):
        return "contact"
    return "none"


def _intersection(a: Point,b: Point,c: Point,d: Point) -> Point:
    rx,ry=b[0]-a[0],b[1]-a[1]
    sx,sy=d[0]-c[0],d[1]-c[1]
    den=rx*sy-ry*sx
    t=((c[0]-a[0])*sy-(c[1]-a[1])*sx)/den
    return (a[0]+t*rx,a[1]+t*ry)


def _paths(items: tuple[tuple[str,Path],...]) -> dict[str,Path]:
    return dict(items)


def _pair_hits(p: Path,q: Path):
    hits=[]
    for i,(a,b) in enumerate(zip(p,p[1:])):
        for j,(c,d) in enumerate(zip(q,q[1:])):
            k=_kind(a,b,c,d)
            if k=="contact":
                return None
            if k=="proper":
                hits.append((i,j,_intersection(a,b,c,d)))
    return hits


def _det_sign(over: Path,oi: int,under: Path,ui: int) -> int:
    a,b=over[oi],over[oi+1]
    c,d=under[ui],under[ui+1]
    det=(b[0]-a[0])*(d[1]-c[1])-(b[1]-a[1])*(d[0]-c[0])
    return 1 if det>0 else -1 if det<0 else 0


def _inside(p: Point,r) -> bool:
    x0,y0,x1,y1=r
    return x0<p[0]<x1 and y0<p[1]<y1


def _on_boundary(p: Point,r) -> bool:
    x0,y0,x1,y1=r
    return ((p[0] in (x0,x1) and y0<=p[1]<=y1)
            or (p[1] in (y0,y1) and x0<=p[0]<=x1))


def _simple(path: Path) -> bool:
    if len(path)<2 or any(a==b for a,b in zip(path,path[1:])):
        return False
    for i,(a,b) in enumerate(zip(path,path[1:])):
        for j in range(i+2,len(path)-1):
            if _kind(a,b,path[j],path[j+1])!="none":
                return False
    return True


def r3_braid_certificate_errors(cert: R3BraidCertificate) -> list[str]:
    errors=[]
    x0,y0,x1,y1=cert.disk
    if not (x0<x1 and y0<y1):
        return ["disk rectangle must have positive width and height"]
    before,after=_paths(cert.before),_paths(cert.after)
    ext0,ext1=_paths(cert.exterior_before),_paths(cert.exterior_after)
    names=("A","B","C")
    if len(cert.before)!=3 or len(cert.after)!=3:
        errors.append("before and after must each list exactly three strands")
    if len(cert.exterior_before)!=3 or len(cert.exterior_after)!=3:
        errors.append("each exterior record must list exactly three strands")
    if set(before)!=set(names) or set(after)!=set(names):
        return ["before and after must each contain exactly strands A, B, C"]
    if set(ext0)!=set(names) or set(ext1)!=set(names):
        errors.append("exterior data must contain exactly strands A, B, C")
    if cert.exterior_before!=cert.exterior_after:
        errors.append("exterior diagram data changed across R3")
    for name in names:
        if name not in ext0:
            continue
        pieces=ext0[name]
        if len(pieces)!=2 or any(len(piece)!=2 for piece in pieces):
            errors.append(f"exterior for strand {name} must contain two endpoint segments")
            continue
        if pieces[0][1]!=before[name][0] or pieces[1][0]!=before[name][-1]:
            errors.append(f"exterior for strand {name} does not attach at its marked endpoints")
        if _inside(pieces[0][0],cert.disk) or _inside(pieces[1][1],cert.disk):
            errors.append(f"exterior for strand {name} enters disk interior")
    for name in names:
        if name not in ext0 or name not in ext1:
            continue
        if len(before[name])<2 or len(after[name])<2:
            errors.append(f"strand {name} has too few vertices")
            continue
        if before[name][0]!=after[name][0] or before[name][-1]!=after[name][-1]:
            errors.append(f"strand {name} attachments changed")
        for label,path in (("before",before[name]),("after",after[name])):
            if not _simple(path):
                errors.append(f"{label} strand {name} is degenerate or self-intersecting")
            if not _on_boundary(path[0],cert.disk) or not _on_boundary(path[-1],cert.disk):
                errors.append(f"{label} strand {name} endpoints must lie on the disk boundary")
            if any(not _inside(p,cert.disk) for p in path[1:-1]):
                errors.append(f"{label} strand {name} has an interior vertex outside disk")
    expected_pairs={tuple(pair) for pair in combinations(names,2)}
    over_map={tuple(sorted(pair)):over for pair,over in cert.over_pairs}
    if set(over_map)!=expected_pairs or len(cert.over_pairs)!=3:
        errors.append("over_pairs must specify exactly one over-strand for AB, AC, BC")
    observed_before={}
    observed_after={}
    signs_before={}
    signs_after={}
    for first,second in combinations(names,2):
        for label,paths,observed,signs in (
            ("before",before,observed_before,signs_before),
            ("after",after,observed_after,signs_after),
        ):
            hits=_pair_hits(paths[first],paths[second])
            if hits is None:
                errors.append(f"{label} strands {first}/{second} have a non-proper contact")
                continue
            if len(hits)!=1:
                errors.append(f"{label} strands {first}/{second} must cross exactly once; got {len(hits)}")
                continue
            i,j,point=hits[0]
            if not _inside(point,cert.disk):
                errors.append(f"{label} crossing {first}/{second} is outside disk interior")
            observed[(first,second)]=point
            over=over_map.get((first,second))
            if over not in (first,second):
                errors.append(f"crossing {first}/{second} has invalid over-strand")
                continue
            under=second if over==first else first
            oi,ui=(i,j) if over==first else (j,i)
            sign=_det_sign(paths[over],oi,paths[under],ui)
            if sign==0:
                errors.append(f"{label} crossing {first}/{second} has zero determinant")
            signs[(first,second)]=sign
    if set(observed_before)!=expected_pairs or set(observed_after)!=expected_pairs:
        pass
    if set(signs_before)==expected_pairs and set(signs_after)==expected_pairs:
        if signs_before!=signs_after:
            errors.append("oriented determinant signs are not preserved pairwise")
    return errors


def r3_crossing_data(cert: R3BraidCertificate):
    before,after=_paths(cert.before),_paths(cert.after)
    result={}
    for label,paths in (("before",before),("after",after)):
        result[label]={}
        for a,b in combinations(("A","B","C"),2):
            hits=_pair_hits(paths[a],paths[b])
            result[label][a+b]=None if hits is None or len(hits)!=1 else hits[0][2]
    return result


def r3_crossing_signs(cert: R3BraidCertificate):
    paths0,paths1=_paths(cert.before),_paths(cert.after)
    over_map={tuple(sorted(pair)):over for pair,over in cert.over_pairs}
    result={}
    for label,paths in (("before",paths0),("after",paths1)):
        result[label]={}
        for a,b in combinations(("A","B","C"),2):
            hits=_pair_hits(paths[a],paths[b])
            if hits is None or len(hits)!=1:
                result[label][a+b]=None
                continue
            i,j,_=hits[0]
            over=over_map.get((a,b))
            under=b if over==a else a
            oi,ui=(i,j) if over==a else (j,i)
            result[label][a+b]=_det_sign(paths[over],oi,paths[under],ui)
    return result
