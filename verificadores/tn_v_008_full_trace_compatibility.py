#!/usr/bin/env python3
"""AH.7.876: exact interior-trace compatibility of the six-point fan chart map."""
from pathlib import Path
import importlib.util
import sympy as sp
from fractions import Fraction as Q

ROOT=Path(__file__).resolve().parents[1]
def load(name,path):
    spec=importlib.util.spec_from_file_location(name,ROOT/path)
    mod=importlib.util.module_from_spec(spec); spec.loader.exec_module(mod)
    return mod

raw=load("ah873","verificadores/tn_v_008_actual_marked_boundary_fan_map.py")
comb=load("ah859","verificadores/tn_v_008_ch33_combinatorial_correspondence.py")
transport=load("transport","verificadores/tn_v_008_common_disk_transport.py")
ORDER=("R_B","R_A","R_C","L_B","L_A","L_C")

def sub(a,b): return (a[0]-b[0],a[1]-b[1])
def det(a,b): return a[0]*b[1]-a[1]*b[0]
def on_segment(p,a,b):
    u=sub(b,a); v=sub(p,a)
    return det(u,v)==0 and min(a[0],b[0])<=p[0]<=max(a[0],b[0]) and min(a[1],b[1])<=p[1]<=max(a[1],b[1])
def segment_parameters(p,q,a,b):
    r=sub(q,p); s=sub(b,a); den=det(r,s)
    if den==0: return None
    z=sub(a,p)
    t=Q(det(z,s),den); u=Q(det(z,r),den)
    if 0<=t<=1 and 0<=u<=1: return t
    return None
def trace_contains_segment(p,q,path):
    cuts={Q(0),Q(1)}
    for a,b in zip(path,path[1:]):
        t=segment_parameters(p,q,a,b)
        if t is not None: cuts.add(t)
    ordered=sorted(cuts)
    for lo,hi in zip(ordered,ordered[1:]):
        t=(lo+hi)/2
        m=(p[0]+t*(q[0]-p[0]),p[1]+t*(q[1]-p[1]))
        if not any(on_segment(m,a,b) for a,b in zip(path,path[1:])):
            return False,m
    return True,None
def trace_inclusion(p,q):
    failures=[]
    for i,(a,b) in enumerate(zip(p,p[1:])):
        ok,witness=trace_contains_segment(a,b,q)
        if not ok: failures.append((i,witness))
    return failures

def main():
    root=transport.ET.parse(transport.SVG).getroot()
    raw_panels=raw.load_boundary()
    states=comb.inv.states_on_common_disk()
    results=[]
    for panel in ("before","after"):
        paths=states[panel]
        source_marks={
          "R_B":tuple(Q(v) for v in paths["B"][-1]),
          "R_A":tuple(Q(v) for v in paths["A"][-1]),
          "R_C":tuple(Q(v) for v in paths["C"][-1]),
          "L_B":tuple(Q(v) for v in paths["B"][0]),
          "L_A":tuple(Q(v) for v in paths["A"][0]),
          "L_C":tuple(Q(v) for v in paths["C"][0]),
        }
        src_poly=tuple(tuple(Q(v) for v in raw_panels[panel][k]) for k in ORDER)
        dst_poly=tuple(source_marks[k] for k in ORDER)
        src_center=(sum(p[0] for p in src_poly)/6,sum(p[1] for p in src_poly)/6)
        dst_center=(sum(p[0] for p in dst_poly)/6,sum(p[1] for p in dst_poly)/6)
        raw_source_paths={n:transport.parse_path(root,f"riii-{panel}-{n}") for n in "ABC"}
        for name in "ABC":
            reference=paths[name]
            try:
                mapped=transport.transport_path(raw_source_paths[name],src_poly,src_center,dst_poly)
            except AssertionError as exc:
                # The six-endpoint polygon may fail to contain the full
                # SVG trace, so the fan map is not defined on that strand.
                message=str(exc)
                print(panel,name,"fan map undefined on complete source trace:",message)
                results.append((panel,name,None,None,[],[],message))
                continue
            # Both inclusions are needed for equality of the complete PL traces.
            fwd=trace_inclusion(mapped,reference)
            rev=trace_inclusion(reference,mapped)
            print(panel,name,"six-fan mapped segments:",len(mapped)-1,
                  "common-transport segments:",len(reference)-1)
            print(panel,name,"mapped-to-reference failures:",len(fwd),
                  "reference-to-mapped failures:",len(rev))
            if fwd: print("  first mapped-only witness:",fwd[0])
            if rev: print("  first reference-only witness:",rev[0])
            results.append((panel,name,len(fwd),len(rev),fwd,rev,None))
    mismatches=[r for r in results if r[2] is None or r[2] or r[3]]
    print("AH.7.876 full interior-trace compatibility audit: COMPLETED")
    print("Trace comparisons (panel,strand,mapped-only segment failures,reference-only segment failures):")
    for row in results:
        panel,name,nf,nr,*rest=row
        print("TRACE_RESULT",panel,name,nf,nr)
    if mismatches:
        print("NEGATIVE CERTIFICATE: the six-point fan construction does not")
        print("provide a compatible map on all complete strand traces.")
        print("For some traces it is undefined because the six-endpoint")
        print("polygon does not contain the entire SVG path; where defined,")
        print("the mapped trace differs from the AH.871 common-disk trace.")
        print("This is an obstruction to this particular six-point fan model,")
        print("not to another disk homeomorphism or ambient isotopy.")
        assert len(mismatches)>0
    else:
        print("The six-point fan map carries all three complete traces")
        print("onto the AH.871 common-disk traces in both panels.")
    print("No common ambient 3D extension is claimed by this trace audit.")

if __name__=="__main__":
    main()
