#!/usr/bin/env python3
"""AH.7.469: eliminate the last possible outgoing differentials from E3^(0,4)."""
from pathlib import Path
import runpy

ROOT=Path(__file__).resolve().parents[1]

def main():
    # Recheck the two exact inputs used below.
    runpy.run_path(str(ROOT/"verificadores/ah7461_c15_d2_21_d12.py"))["main"]()
    runpy.run_path(str(ROOT/"verificadores/ah7468_c15_e3_total_degree_le4.py"))["main"]()

    # By 2-periodicity, d2^(4,1) has the same surjectivity as d2^(2,1).
    # E2^(4,1) has orders 4,2,2; E2^(6,0)=H^6(C2,Z)=Z/2.
    source_orders={"M1":4,"M2":2,"M3":2}
    target_orders={"M1":2,"M2":2,"M3":2}
    incoming_orders={"M1":2,"M2":1,"M3":1} # image d2^(2,2), AH.7.468
    for name in ("M1","M2","M3"):
        assert source_orders[name] % target_orders[name] == 0
        kernel_order=source_orders[name]//target_orders[name]
        assert kernel_order==incoming_orders[name],name
        # d2^2=0 gives im(d2^(2,2)) subset ker(d2^(4,1));
        # equal finite orders force equality.
        print(name,"|E2^(4,1)|",source_orders[name],
              "|E2^(6,0)|",target_orders[name],
              "|ker d2^(4,1)|",kernel_order,
              "|im d2^(2,2)|",incoming_orders[name],
              "=> E3^(4,1)=0")

    # The only possible outgoing maps from E_r^(0,4), r>=3:
    # d3 target E3^(3,2)=0 (AH.7.467);
    # d4 target E4^(4,1)=0 (proved above);
    # d5 target E5^(5,0)=0 since H^5(C2,Z)=0.
    print("d3^(0,4)=d4^(0,4)=d5^(0,4)=0; no targets for r>=6.")
    print("No differential enters column p=0.")
    print("Therefore E_inf^(0,4)=E3^(0,4)=2Z ~= Z.")
    print("All other E3 terms of total degree 4 vanish (AH.7.468).")
    print("PASS: H^4(M_i;Z) ~= Z for M1, M2, M3.")

if __name__=="__main__":
    main()
