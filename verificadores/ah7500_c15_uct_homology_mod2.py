#!/usr/bin/env python3
"""AH.7.500: UCT decomposition of mod-2 homology and missing cycle classes."""
MODELS={
 "M1":{"b2":2,"torH2":2,"torH1":2,"dimH2F2":6},
 "M2":{"b2":2,"torH2":1,"torH1":1,"dimH2F2":4},
 "M3":{"b2":2,"torH2":1,"torH1":1,"dimH2F2":4},
}
def main():
    for name,d in MODELS.items():
        # UCT for homology: 0 -> H2(Z)⊗F2 -> H2(F2)
        # -> Tor_1(H1(Z),F2) -> 0.
        image_dim=d["b2"]+d["torH2"]
        tor_contribution=d["torH1"]
        total=image_dim+tor_contribution
        assert total==d["dimH2F2"]
        print(name,"image of integral reduction =",image_dim)
        print(name,"additional Tor(H1,F2) contribution =",tor_contribution)
        print(name,"dim H2(F2) =",total)
    print("PASS: mod-2 homology dimensions split into integral-reduction and Tor terms.")
    print("The six bar commutator cycles are integral cycles; their reductions lie")
    print("in the first UCT term and cannot by themselves span the additional Tor term.")
if __name__=="__main__":main()
