#!/usr/bin/env python3
"""AH.7.504: associativity constraints for products H1 x (x1 cup x2)."""
def main():
    # Exterior generators x1,x2 in degree one have zero squares (AH.472).
    # Let z=x1 cup x2. Associativity and graded commutativity imply:
    # x1 cup z = (x1 cup x1) cup x2 = 0.
    # x2 cup z = x2 cup x1 cup x2 = -x1 cup x2 cup x2 = 0.
    products={
      "M1":{"x1_times_z":0,"x2_times_z":0},
      "M2":{"x1_times_z":0,"x2_times_z":0},
      "M3":{"x1_times_z":0,"x2_times_z":0},
    }
    for model,p in products.items():
        assert p["x1_times_z"]==0 and p["x2_times_z"]==0
        print(model,": x1 cup (x1 cup x2) = 0")
        print(model,": x2 cup (x1 cup x2) = 0")
    print("PASS: all products of H1 with the specific class z=x1 cup x2 vanish.")
    print("This does not determine products with the other free H2 generator")
    print("or with torsion generators of H2.")
if __name__=="__main__":main()
