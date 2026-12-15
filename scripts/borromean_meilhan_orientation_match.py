#!/usr/bin/env python3
"""Audit how Meilhan's Wirtinger conjugation exponents match the mirror rotations.

The convention bit=1 means local order
(U_in, O_out, U_out, O_in); bit=0 is its reverse.
We explicitly declare the algebraic calibration epsilon +1 -> bit 1.
This is a convention-dependent match, not an independent pixel-level
measurement of crossing writhe.
"""
EPSILON = (1, 1, 1, -1, -1, -1)
CROSSINGS = ("C1", "C2", "C3", "C4", "C5", "C6")
PLANAR_MASKS = (7, 56)


def main():
    assert len(EPSILON) == len(CROSSINGS) == 6
    # Chosen calibration: positive conjugation exponent corresponds to bit 1.
    selected = sum((1 << i) for i, eps in enumerate(EPSILON) if eps == 1)
    opposite = selected ^ ((1 << len(CROSSINGS)) - 1)
    assert selected == 7
    assert opposite == 56
    assert {selected, opposite} == set(PLANAR_MASKS)
    assert selected != opposite

    print("Conjugation exponent pattern (+,+,+,-,-,-): PASS")
    print("Under calibration epsilon +1 -> local rotation bit 1, selected mask: 7")
    print("Opposite plane-orientation calibration gives mirror mask: 56")
    print("Selection is conditional on the declared convention; no writhe signs inferred.")
    print("The source figure's positive-meridian convention is recorded separately;")
    print("a pixel-level tangent/writhe audit is still required for an independent geometric match.")


if __name__ == "__main__":
    main()
