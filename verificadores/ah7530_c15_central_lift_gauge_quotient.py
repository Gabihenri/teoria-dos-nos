#!/usr/bin/env python3
"""AH.7.530-C15: quotient the class-two lift ansatz by generator-lift changes."""
import importlib.util
from pathlib import Path
spec=importlib.util.spec_from_file_location("ah7529",Path("verificadores/ah7529_c15_class2_central_lift_constraints.py"))
base=importlib.util.module_from_spec(spec);spec.loader.exec_module(base)

def main():
    for name,d in base.MODELS.items():
        H,a=d["H"],d["a"]
        # Parameter order: six c_ij, four b_j, q.
        columns=[]
        for i in range(4):
            col=[0]*11
            # t_i' = z^{u_i} t_i leaves commutators unchanged.
            # b'_j = b_j + u_j + (H^T u)_j.
            for j in range(4):
                col[6+j]=(int(i==j)+H[i][j])&1
            # q' = q + <a,u>.
            col[10]=a[i]&1
            columns.append(col)
        action=[list(row) for row in zip(*columns)]
        rank=base.rank_f2(action)
        raw=11-base.rank_f2(base._equations(H,a)) if hasattr(base,"_equations") else None
        # Reconstruct the consistency matrix exactly as in AH.529.
        equations=[]
        for j in range(4):
            row=[0]*11
            row[6+j]^=1
            for k in range(4): row[6+k]^=H[k][j]&1
            for idx,(u,v) in enumerate(base.PAIRS):
                if u==j: row[idx]^=a[v]&1
                if v==j: row[idx]^=a[u]&1
            equations.append(row)
        for i,j in base.PAIRS:
            row=[0]*11
            for idx,(u,v) in enumerate(base.PAIRS):
                row[idx]^=(H[u][i]*H[v][j]+H[v][i]*H[u][j]
                           +int(u==i and v==j)+int(v==i and u==j))&1
            equations.append(row)
        eqrank=base.rank_f2(equations)
        # Check every generator-lift change preserves the consistency equations.
        for col in columns:
            assert all(sum(x*y for x,y in zip(row,col))%2==0 for row in equations)
        quotient_dimension=11-eqrank-rank
        print(name,"constraint rank =",eqrank,"raw solution dimension =",11-eqrank)
        print(name,"lift-change action rank =",rank,"quotient parameter dimension =",quotient_dimension)
        print(name,"lift-change kernel dimension =",4-rank)
    print("PASS: generator-lift changes preserve constraints and quotient dimensions computed over F2.")
    print("This is only the quotient of the stated class-two ansatz, not a classification of H^2.")

if __name__=="__main__":main()
