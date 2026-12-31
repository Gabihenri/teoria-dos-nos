#!/usr/bin/env python3
"""AH.7.535-C15: factor sets from corrected central class-two lift data."""
import importlib.util
from itertools import product
from pathlib import Path
spec=importlib.util.spec_from_file_location("audit",Path("verificadores/ah7531_c15_full_class2_relation_audit.py"))
audit=importlib.util.module_from_spec(spec);spec.loader.exec_module(audit)

def mv(H,w):\n    return tuple(sum(H[i][j]*w[j] for j in range(4)) for i in range(4))\n\ndef base_mul(H,a,g,h):
    v,e=g;w,d=h
    Hw=mv(H,w) if e else w
    shift=a if e and d else (0,0,0,0)
    return (tuple(v[i]+Hw[i]+shift[i] for i in range(4)),(e+d)%2)

def factor(H,a,p,g,h):
    c=p[:6];b=p[6:10];q=p[10]
    v,e=g;w,d=h
    if e:
        image=audit.phi((w,0),H,b,c)
        X=image[0];central=image[1]
    else:
        X=w;central=0
    # Multiply t^v by the translation part of phi^e(t^w).
    central=(central+audit.f(v,X,c))%2
    V=tuple(v[i]+X[i] for i in range(4))
    if e and d:
        central=(central+q+audit.f(V,a,c))%2
    return central

def main():
    vectors=list(product((-1,0,1),repeat=4))
    elements=[(v,e) for v in vectors for e in (0,1)]
    for name,d in audit.base.MODELS.items():
        H,a=d["H"],d["a"]
        # Choose one lexicographically least valid tuple; the trivial tuple is
        # always valid and is enough to test the factor-set construction path.
        candidates=[p for p in product((0,1),repeat=11) if audit.valid(H,a,p)]
        p=next((p for p in candidates if any(factor(H,a,p,g,h) for g in elements for h in elements)),None)
        assert p is not None, "no nontrivial factor-set representative found"
        assert audit.valid(H,a,p)
        for g in elements:
            assert factor(H,a,p,g,( (0,0,0,0),0))==0
            assert factor(H,a,p,((0,0,0,0),0),g)==0
        tested=0
        for g in elements:
            for h in elements:
                gh=base_mul(H,a,g,h)
                for k in elements:
                    hk=base_mul(H,a,h,k)
                    lhs=(factor(H,a,p,g,h)+factor(H,a,p,gh,k))%2
                    rhs=(factor(H,a,p,h,k)+factor(H,a,p,g,hk))%2
                    assert lhs==rhs,(name,g,h,k,lhs,rhs,p)
                    tested+=1
        print(name,"chosen representative =",p)
        print(name,"normalized factor-set identity triples checked =",tested)
    print("PASS: constructed normalized factor sets satisfy the bar 2-cocycle identity on the finite audit domain.")
    print("The identity for all group elements follows from the exact presentation relations only if the extension presentation is established; finite testing alone is not a global proof.")
    print("The selected representative is a computational witness, not a classification of all H^2.")

if __name__=="__main__":main()
