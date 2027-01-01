#!/usr/bin/env python3
"""AH.7.747-C15 — audit of lift-square data before classifying N/Z."""
from itertools import product
def abelian_groups_order_eight():
 return {"C8":(8,), "C4xC2":(4,2), "C2xC2xC2":(2,2,2)}
def main():
 candidates=abelian_groups_order_eight()
 assert len(candidates)==3
 assert all(__import__("math").prod(inv)==8 for inv in candidates.values())
 # An order-eight abelian quotient is not determined by its order.
 # The invariant factors are determined by the squares of chosen lifts.
 for name,inv in candidates.items():
  print(f"candidate {name}: invariant factors {inv}")
 print("PASS: order 8 alone leaves three nonisomorphic abelian possibilities.")
 print("No C2^3 classification is certified until explicit lift squares are computed.")
 print("No automorphism-group or quadratic-form classification is inferred.")
if __name__=="__main__":main()
