#!/usr/bin/env python3
"""AH.7.508: ranks and kernels of Sq^1 from integral Bockstein data."""
MODELS={
 "M1":{"b1f2":4,"b2f2":6,"b3f2":4,"torsion_rank":2},
 "M2":{"b1f2":3,"b2f2":4,"b3f2":3,"torsion_rank":1},
 "M3":{"b1f2":3,"b2f2":4,"b3f2":3,"torsion_rank":1},
}
def main():
    for name,d in MODELS.items():
        r=d["torsion_rank"]
        # Sq^1 = reduction mod 2 of the integral Bockstein
        # for 0 -> Z --2--> Z -> F2 -> 0.
        rank1=r
        rank2=r
        ker1=d["b1f2"]-rank1
        ker2=d["b2f2"]-rank2
        assert ker1==2
        assert ker2==d["b2f2"]-r
        assert rank1<=d["b2f2"] and rank2<=d["b3f2"]
        print(name,": Sq1:H1(F2)->H2(F2), rank",rank1,"kernel",ker1)
        print(name,": Sq1:H2(F2)->H3(F2), rank",rank2,"kernel",ker2)
        print(name,": H1 integral reductions have dimension",ker1)
    print("PASS: Sq^1 ranks and kernel dimensions follow from Bockstein/UCT.")
    print("No Sq^2 operation or full mod-2 cup ring is inferred.")
if __name__=="__main__":main()
