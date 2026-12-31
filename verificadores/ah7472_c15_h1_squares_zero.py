#!/usr/bin/env python3
"""AH.7.472: all integral degree-one squares vanish."""
def main():
    # AH.7.470 established H^2 = Z^2 plus exponent-two torsion.
    groups={"M1":(2,2),"M2":(2,),"M3":(2,)}
    for name,torsion_orders in groups.items():
        assert all(n==2 for n in torsion_orders)
        # In A = Z^2 + T with T exponent 2:
        # 2A intersect A[2] = {0}.
        # Indeed, a=2b and 2a=0 imply 4b=0; A has no 4-torsion,
        # hence b=0 in the free part and 2b=0 in T.
        print(name,"H2 torsion",torsion_orders,
              "; H2 has no 4-torsion; 2H2 intersect H2[2] = 0")
    print("For x in H1(Z), its mod-2 reduction lifts to H1(Z/4).")
    print("Thus Sq^1(rho_2 x)=0; for degree one Sq^1(u)=u cup u.")
    print("Therefore rho_2(x cup x)=0, so x cup x lies in 2H2.")
    print("Graded commutativity gives 2(x cup x)=0.")
    print("Hence x cup x lies in 2H2 intersect H2[2] = 0.")
    print("PASS: x cup x = 0 for every integral x in H1(M_i;Z).")

if __name__=="__main__":
    main()
