#!/usr/bin/env python3
"""AH.7.855: exact vertex-aware endpoint crossing census in the common PL disk."""
from pathlib import Path
import importlib.util
import xml.etree.ElementTree as ET
from fractions import Fraction as Q

ROOT=Path(__file__).resolve().parents[1]
SOURCE=ROOT/"verificadores"/"tn_v_008_common_disk_transport.py"
spec=importlib.util.spec_from_file_location("transport",SOURCE)
tr=importlib.util.module_from_spec(spec); spec.loader.exec_module(tr)


def segment_hit(p,p2,q,q2):
    r=tr.sub(p2,p); s=tr.sub(q2,q); den=tr.det(r,s)
    if den==0:
        return None
    t=Q(tr.det(tr.sub(q,p),s),den)
    u=Q(tr.det(tr.sub(q,p),r),den)
    if 0<=t<=1 and 0<=u<=1:
        return tr.add(p,tr.mul(t,r)),t,u
    return None


def census(paths,left,right):
    hits=[]
    for i,(p,p2) in enumerate(zip(paths[left],paths[left][1:])):
        for j,(q,q2) in enumerate(zip(paths[right],paths[right][1:])):
            hit=segment_hit(p,p2,q,q2)
            if hit is not None:
                point,t,u=hit
                hits.append((point,i,j,t,u))
    grouped={}
    for point,i,j,t,u in hits:
        grouped.setdefault(point,[]).append((i,j,t,u))
    result=[]
    for point,incidences in sorted(grouped.items()):
        result.append((point,tuple(incidences)))
    return result


def main():
    root=ET.parse(tr.SVG).getroot()
    model=tuple((Q(x),Q(y)) for x,y in tr.MODEL)
    totals={}
    for panel in ("before","after"):
        polygon=tuple((Q(x),Q(y)) for x,y in tr.POLYGONS[panel])
        center=tuple(Q(x) for x in tr.CENTERS[panel])
        raw={name:tr.parse_path(root,f"riii-{panel}-{name}") for name in tr.LABELS}
        paths={name:tr.transport_path(raw[name],polygon,center,model)
               for name in tr.LABELS}
        print("PANEL",panel)
        for pair in (("A","B"),("A","C"),("B","C")):
            found=census(paths,*pair)
            totals[(panel,"".join(pair))]=len(found)
            print("PAIR","".join(pair),"unique geometric intersections",len(found))
            for point,incidences in found:
                print("POINT",point,"segment incidences",len(incidences),
                      "indices",tuple((x[0],x[1]) for x in incidences))
            assert len(found)==1,(panel,pair,found)
    for pair in ("AB","AC","BC"):
        assert totals[("before",pair)]==totals[("after",pair)]==1
    print("AH.7.855 vertex-aware endpoint crossing census: PASS")
    print("Each strand pair has exactly one unique geometric intersection")
    print("in both endpoint diagrams, including vertex incidences.")
    print("This endpoint census does not classify intermediate-time events,")
    print("over/under data, or ambient isotopy.")


if __name__=="__main__":
    main()
