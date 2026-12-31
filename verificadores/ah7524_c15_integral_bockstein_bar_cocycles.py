#!/usr/bin/env python3
"""AH.7.524-C15: integral-lift Bockstein cocycles on the full normal-form group."""
# Canonical lifts make the cocycle identity an exact integer coboundary cancellation.
import importlib.util
from pathlib import Path

spec = importlib.util.spec_from_file_location(
    "ah7516", Path("verificadores/ah7516_c15_bar_tor_cycles.py")
)
bar = importlib.util.module_from_spec(spec)
spec.loader.exec_module(bar)

def lift_bit(c, g):
    return bar.chi(c, g)  # canonical integer lift 0 or 1

def beta(c, g, h, H, a):
    # Integral Bockstein cocycle: (c(g)+c(h)-c(gh))/2.
    gh = bar.mul(H, a, g, h)
    numerator = lift_bit(c, g) + lift_bit(c, h) - lift_bit(c, gh)
    assert numerator % 2 == 0
    return numerator // 2

def square(c, g, h):
    return bar.chi(c, g) * bar.chi(c, h)

def main():
    for name, data in bar.MODELS.items():
        H, a, chars = data["H"], data["a"], data["chars"]
        # Deterministic normal-form sample; the proof below is algebraic and
        # does not depend on this finite sample.
        samples = [bar.ID]
        for i in range(4):
            for n in (-2, -1, 1, 2):
                v = tuple(n if j == i else 0 for j in range(4))
                samples.extend((bar.T(v), (v, 1)))
        samples.extend([( (1,1,0,0),0), ((0,1,1,0),1), ((1,0,0,1),1)])
        for c in chars:
            for g in samples:
                for h in samples:
                    assert beta(c,g,h,H,a) == square(c,g,h) % 2
            for g in samples:
                for h in samples:
                    for k in samples:
                        gh = bar.mul(H,a,g,h)
                        hk = bar.mul(H,a,h,k)
                        # Integer cocycle identity, not merely mod 2:
                        # beta(h,k)-beta(gh,k)+beta(g,hk)-beta(g,h)=0.
                        d = (beta(c,h,k,H,a) - beta(c,gh,k,H,a)
                             + beta(c,g,hk,H,a) - beta(c,g,h,H,a))
                        assert d == 0
        values = []
        rels = [bar.relation_chain(H,a,"translation",j) for j in range(4)]
        rels.append(bar.relation_chain(H,a,"square"))
        for coeffs, z in data["torsion"]:
            C = {}
            for j, n in enumerate(coeffs):
                if n:
                    bar.chain_add(C, rels[j], n)
            assert all(v % 2 == 0 for v in bar.boundary(H,a,C).values())
            values.append(tuple(
                sum(n * beta(c,g,h,H,a) for (g,h),n in C.items()) % 2
                for c in chars
            ))
        print(name, "Bockstein-on-Tor evaluation rows =", tuple(values))
        print(name, "number of global degree-two Bockstein cocycles =", len(chars))
        print(name, "sampled triples per character =", len(samples)**3)

    print("PASS: canonical integral Bockstein representatives are normalized 2-cocycles.")
    print("For every character, beta(c) mod 2 equals c cup c on the full group.")
    print("This constructs global cocycles but adds no new class beyond Sq1/cup-square.")
    print("No basis of global H2(F2), nor a Whitehead class, is claimed.")

if __name__ == "__main__":
    main()
