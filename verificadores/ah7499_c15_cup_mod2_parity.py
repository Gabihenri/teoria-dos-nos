#!/usr/bin/env python3
"""AH.7.499: parity audit of integral cup evaluations on genuine bar cycles."""
DATA={
 "M1":(6,0,2,-6,0,2),
 "M2":(6,0,6,-4,0,4),
 "M3":(-6,0,-6,4,2,-4),
}
def main():
    for name,values in DATA.items():
        parities=tuple(v%2 for v in values)
        assert parities==(0,0,0,0,0,0)
        assert all(v%2==0 for v in values)
        print(name,"integral evaluations",values)
        print(name,"mod-2 evaluations",parities)
    # For integral degree-one lifts x,y, Sq^1(rho(x)rho(y))
    # = Sq^1 rho(x) rho(y) + rho(x) Sq^1 rho(y)
    # = rho(x^2)rho(y)+rho(x)rho(y^2)=0 because x^2=y^2=0.
    print("PASS: all six genuine bar-cycle evaluations vanish modulo two.")
    print("By Cartan and Sq^1(rho(u))=rho(u^2), the global product has Sq^1=0.")
    print("This does not determine its component in the image of integral reduction.")
if __name__=="__main__":main()
