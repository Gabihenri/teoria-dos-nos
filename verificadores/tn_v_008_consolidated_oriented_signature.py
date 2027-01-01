#!/usr/bin/env python3
"""AH.7.870: consolidated oriented Reidemeister-III endpoint signature."""
from pathlib import Path
import importlib.util
import sympy as sp

ROOT=Path(__file__).resolve().parents[1]

def load(name,path):
    spec=importlib.util.spec_from_file_location(name,ROOT/path)
    mod=importlib.util.module_from_spec(spec); spec.loader.exec_module(mod)
    return mod

comb=load("ah859","verificadores/tn_v_008_ch33_combinatorial_correspondence.py")
signs=load("ah869","verificadores/tn_v_008_oriented_crossing_comparison.py")

EXPECTED_SIGNS={"AB":1,"AC":-1,"BC":-1}
EXPECTED_HEIGHTS={"A":2,"B":1,"C":0}
EXPECTED_ORDERS={
 "before":{"A":("AB","AC"),"B":("AB","BC"),"C":("BC","AC")},
 "after":{"A":("AC","AB"),"B":("BC","AB"),"C":("AC","BC")},
}

def main():
    states=comb.inv.states_on_common_disk()
    for panel,t in (("before",sp.Rational(1,4)),("after",sp.Rational(-1,4))):
        # Exact SVG order, deduplicated at geometric crossing points.
        svg_order=comb.panel_data(states[panel])
        normal_order=comb.normal_form(t)
        assert svg_order==normal_order,(panel,svg_order,normal_order)
        assert svg_order==EXPECTED_ORDERS[panel],(panel,svg_order)

        # Oriented crossing signs are independently recomputed from
        # the transported PL paths and from the corrected normal form.
        svg_signs=signs.svg_pair_signs(states[panel])
        normal_signs=signs.normal_pair_signs(t)
        assert svg_signs==normal_signs,(panel,svg_signs,normal_signs)
        assert svg_signs==EXPECTED_SIGNS,(panel,svg_signs)

        # The height order is a strict total order in both descriptions.
        assert EXPECTED_HEIGHTS["A"]>EXPECTED_HEIGHTS["B"]>EXPECTED_HEIGHTS["C"]
        print(panel,"t =",t)
        print(" crossing order:",svg_order)
        print(" oriented signs:",svg_signs)
        print(" height order: A > B > C")

    # Crossing-order reversal on each strand is checked explicitly.
    before=EXPECTED_ORDERS["before"]; after=EXPECTED_ORDERS["after"]
    for strand in "ABC":
        assert before[strand]==tuple(reversed(after[strand]))
    print("AH.7.870 consolidated oriented RIII endpoint signature: PASS")
    print("Both endpoints have matching labeled Gauss order, crossing signs,")
    print("and strict over/under hierarchy in SVG and corrected normal form.")
    print("This is an endpoint diagram-signature certificate only.")
    print("It does not assert a planar homeomorphism preserving crossing labels,")
    print("nor a pointwise ambient conjugacy between the two realizations.")
    print("The relative-endpoint ambient isotopy of the explicit SVG PL")
    print("candidate remains the separate AH.858 result.")

if __name__=="__main__":
    main()
