#!/usr/bin/env python3
"""Stage 370: truncated Magnus expansion of the marked axis translation."""
import json
from collections import defaultdict
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SOURCE = ROOT / "certificados/borromean_stage338_singular_axis_generator.json"
OUT = ROOT / "certificados/borromean_stage370_axis_word_magnus_expansion.json"
DEGREE = 4


def multiply(a, b, degree):
    out = defaultdict(int)
    for x, cx in a.items():
        for y, cy in b.items():
            z = x + y
            if len(z) <= degree:
                out[z] += cx * cy
    return {k: v for k, v in out.items() if v}


def inverse(series, degree):
    # Every Magnus series has constant term 1: (1+u)^-1 = sum (-u)^k.
    u = dict(series)
    u[()] = u.get((), 0) - 1
    result = {(): 1}
    power = {(): 1}
    for k in range(1, degree + 1):
        power = multiply(power, u, degree)
        for monomial, coefficient in power.items():
            result[monomial] = result.get(monomial, 0) + ((-1) ** k) * coefficient
    return {k: v for k, v in result.items() if v}


def generator(index):
    return {(): 1, (index,): 1}


def magnus(word, degree):
    result = {(): 1}
    for name, exponent in word:
        index = {"m1": 1, "m2": 2, "m3": 3}[name]
        factor = generator(index)
        if exponent == -1:
            factor = inverse(factor, degree)
        elif exponent != 1:
            raise ValueError("Only unit exponents are supported")
        result = multiply(result, factor, degree)
    return result


def grouped(series):
    out = {}
    for degree in range(1, DEGREE + 1):
        terms = []
        for monomial, coefficient in sorted(series.items()):
            if len(monomial) == degree and coefficient:
                terms.append({"monomial": "".join(f"X{i}" for i in monomial), "coefficient": coefficient})
        out[str(degree)] = terms
    return out


def main():
    source = json.loads(SOURCE.read_text(encoding="utf-8"))
    raw = source["wirtinger_image"]["word"]
    word = [(name, exponent) for name, exponent in raw]
    assert word == [("m1",1),("m2",1),("m1",-1),("m3",1),("m1",1)]
    expansion = magnus(word, DEGREE)
    assert expansion.get((), 0) == 1
    expected = {
        (1,):1, (2,):1, (3,):1,
        (1,2):1, (2,3):1, (3,1):1,
        (1,2,3):1, (2,1,3):-1, (2,3,1):1,
        (1,2,1,3):-1, (1,2,3,1):1, (2,1,1,3):1, (2,1,3,1):-1
    }
    observed = {k:v for k,v in expansion.items() if len(k)>0}
    assert observed == expected, (observed, expected)
    linear = [expansion.get((i,),0) for i in (1,2,3)]
    assert linear == [1,1,1]
    degree2 = {k:v for k,v in expansion.items() if len(k)==2}
    assert degree2 == {(1,2):1,(2,3):1,(3,1):1}

    payload = {
        "stage":370,
        "status":"truncated_magnus_expansion_of_filled_axis_translation_certified",
        "source":"certificados/borromean_stage338_singular_axis_generator.json",
        "group_context":"The word is the image in the Borromean exterior group after filling the lifted axis; it is not a word in the unfilled four-component exterior group.",
        "marked_word":[["m1",1],["m2",1],["m1",-1],["m3",1],["m1",1]],
        "magnus_convention":"m_i maps to 1+X_i and m_i^-1 maps to 1-X_i+X_i^2-X_i^3+X_i^4, with noncommuting variables and truncation above degree 4.",
        "expansion_by_degree":grouped(expansion),
        "checks":{
            "constant_term_one":True,
            "linear_part_X1_plus_X2_plus_X3":True,
            "quadratic_part_X1X2_plus_X2X3_plus_X3X1":True,
            "all_terms_through_degree_four_exact":True,
            "abelianization_matches_stage338_vector_1_1_1":True
        },
        "interpretation":{
            "linear_part":"Recovers the primitive homology class (1,1,1) of the marked axis translation.",
            "higher_terms":"Record noncommutative information about this chosen word in the filled Borromean group and chosen meridian marking.",
            "not_a_four_component_milnor_invariant":True,
            "not_the_axis_meridian":True,
            "not_a_lift_to_pi1_unfilled_exterior":True
        },
        "limitations":[
            "Filling the axis kills its meridian, so the quotient map from the four-component exterior group to the Borromean exterior group loses the meridian and its peripheral conjugacy data.",
            "The Magnus expansion computed here is for the image of the axis longitude/translation word after filling, not for a based longitude in the four-component link exterior.",
            "No four-component Milnor invariant or quotient-link isotopy classification follows from this expansion."
        ],
        "conclusion":{
            "magnus_expansion_of_marked_filled_word_computed_through_degree_four":True,
            "axis_peripheral_system_recovered":False,
            "four_component_link_group_recovered":False,
            "four_component_milnor_invariants_computed":False
        },
        "verifier":"scripts/borromean_stage370_axis_word_magnus_expansion.py"
    }
    OUT.write_text(json.dumps(payload, indent=2) + "\n", encoding="utf-8")
    print("Magnus expansion through degree four: PASS")
    print("Linear term agrees with homology vector (1,1,1): PASS")
    print("Quadratic noncommutative terms verified exactly: PASS")
    print("No four-component Milnor invariant is claimed: PASS")


if __name__ == "__main__":
    main()
