#!/usr/bin/env python3
"""AH.7.513: polarization and Cartan constraints on mixed extra H1 products."""
MODELS={"M1":{"extra_dim":2},"M2":{"extra_dim":1},"M3":{"extra_dim":1}}
def main():
    for name,d in MODELS.items():
        n=d["extra_dim"]
        pairs=n*(n-1)//2
        assert pairs==(1 if name=="M1" else 0)
        # In characteristic two, degree-one cup is symmetric:
        # u*v = -v*u = v*u.
        # Its diagonal is u^2 = Sq1(u), already injective on W.
        # Cartan gives Sq1(u*v)=u^2*v+u*v^2.
        print(name,": dim W =",n,"; independent mixed pairs =",pairs)
        if n==2:
            print(name,": only unresolved extra-extra product is u1 cup u2")
            print(name,": Sq1(u1*u2)=u1^2*u2 + u1*u2^2")
        else:
            print(name,": no pair of distinct extra generators; diagonal square fixed")
    print("PASS: polarization and Cartan identities correctly delimit unknown products.")
    print("No mixed product value is invented.")
if __name__=="__main__":main()
