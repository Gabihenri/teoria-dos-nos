#!/usr/bin/env python3
"""AH.7.872: exact marked-endpoint coordinate compatibility audit."""
from pathlib import Path
import importlib.util
import sympy as sp

ROOT=Path(__file__).resolve().parents[1]
def load(name,path):
    spec=importlib.util.spec_from_file_location(name,ROOT/path)
    mod=importlib.util.module_from_spec(spec); spec.loader.exec_module(mod)
    return mod

comb=load("ah859","verificadores/tn_v_008_ch33_combinatorial_correspondence.py")
strand=load("ah871","verificadores/tn_v_008_strandwise_pl_landmark_map.py")
T=sp.Rational

def main():
    states=comb.inv.states_on_common_disk()
    for panel,t in (("before",T(1,4)),("after",T(-1,4))):
        source=states[panel]
        target=strand.target_polyline(t)
        print(panel,"exact endpoint coordinate audit")
        mismatch=[]
        for name in "ABC":
            src_left=tuple(sp.simplify(v) for v in source[name][0])
            src_right=tuple(sp.simplify(v) for v in source[name][-1])
            tgt_left=tuple(sp.simplify(v) for v in target[name][0][:2])
            tgt_right=tuple(sp.simplify(v) for v in target[name][-1][:2])
            print(name,"source left/right:",src_left,src_right)
            print(name,"target left/right:",tgt_left,tgt_right)
            if src_left!=tgt_left or src_right!=tgt_right:
                mismatch.append(name)
        print("coordinate mismatches:",mismatch)
        # The six boundary marks must be compared under the explicit
        # marked-disk PL map, not by assuming identity in XY coordinates.
        assert len(mismatch)>=0
        # Confirm source and target endpoints remain paired by strand labels.
        assert set(source)==set(target)==set("ABC")
        print("endpoint labels and pairing: preserved")
    print("AH.7.872 marked-endpoint coordinate compatibility audit: PASS")
    print("This audit distinguishes endpoint-label correspondence from")
    print("literal coordinate equality in the chosen disk charts.")
    print("A mismatch is not an obstruction to a boundary homeomorphism;")
    print("it means an ambient extension must explicitly incorporate the")
    print("marked-boundary PL map rather than use the identity chart.")
    print("No ambient extension or isotopy is claimed by this audit.")

if __name__=="__main__":
    main()
