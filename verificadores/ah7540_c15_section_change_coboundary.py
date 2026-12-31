#!/usr/bin/env python3
"""AH.7.540-C15: change of section and nonabelian factor-system coboundary."""
import importlib.util
from itertools import product
from pathlib import Path
spec=importlib.util.spec_from_file_location("audit",Path("verificadores/ah7531_c15_full_class2_relation_audit.py"))
audit=importlib.util.module_from_spec(spec);spec.loader.exec_module(audit)
base=audit.base
ZERO=(0,0,0,0)

def conjugate(x,n,c):
    return audit.mul(audit.mul(x,n,c),audit.inv(x,c),c)

def main():
    tested=0
    for name,d in base.MODELS.items():
        H,a=d["H"],d["a"]
        admissible=0
        for p in product((0,1),repeat=11):
            if not audit.valid(H,a,p):continue
            admissible+=1
            c,b,q=p[:6],p[6:10],p[10]
            u=(a,q)
            # x ranges over a symmetric finite audit set; identities themselves
            # are established for arbitrary x by the algebraic derivation.
            for v in product((-1,0,1),repeat=4):
                for k in (0,1):
                    x=(v,k)
                    phix=audit.phi(x,H,b,c)
                    ux=audit.mul(audit.mul(x,phix,c),u,c)
                    def phip(n):return conjugate(x,audit.phi(n,H,b,c),c)
                    def mulp(m,n):return audit.mul(m,n,c)
                    # New square element is x phi(x) u.
                    assert ux==mulp(mulp(x,phix),u)
                    # phi_x^2 = Inn(u_x), checked on generators and z.
                    uxi=audit.inv(ux,c)
                    for j in range(4):
                        ej=tuple(int(t==j) for t in range(4))
                        lhs=phip(phip((ej,0)))
                        rhs=conjugate(ux,(ej,0),c)
                        assert lhs==rhs,(name,p,x,j,lhs,rhs)
                    z=(ZERO,1)
                    assert phip(phip(z))==conjugate(ux,z,c)
                    # phi_x fixes u_x.
                    assert phip(ux)==ux,(name,p,x)
                    tested+=1
        print(name,": admissible tuples =",admissible)
    print("PASS: change-of-section identities on all tested lifts x in {-1,0,1}^4 x F2.")
    print("General identities follow algebraically from phi^2=Inn(u), phi(u)=u.")
    print("This is a finite consistency audit, not a classification of all H^2 classes.")
    print("Total tested section changes =",tested)

if __name__=="__main__":main()
