#!/usr/bin/env python3
"""Minimal synthetic fixture for the planar RII verifier.

This is an auxiliary combinatorial test map, NOT a transcription of Carmi–Cohen
G1 and NOT a knot-diagram model for the residual block Z.
"""
from dataclasses import replace

from verify_planar_rii_bigon import (
    Crossing, BigonCertificate, require_valid_bigon, validate_bigon
)


def build_fixture() -> BigonCertificate:
    # The candidate bigon sides are a1--b1 and a2--b2.
    # The remaining darts are paired as local loops solely to close the map.
    return BigonCertificate(
        edge_pairs=(
            ("a1", "b1"),
            ("a2", "b2"),
            ("a3", "a4"),
            ("b3", "b4"),
        ),
        crossings=(
            Crossing(
                vertex="A",
                cyclic_darts=("a1", "a2", "a3", "a4"),
                strand_by_dart=("X", "Y", "X", "Y"),
                over_strand="X",
                sign=1,
            ),
            Crossing(
                vertex="B",
                cyclic_darts=("b1", "b3", "b4", "b2"),
                strand_by_dart=("X", "Y", "X", "Y"),
                over_strand="X",
                sign=-1,
            ),
        ),
        rotation=(
            ("A", ("a1", "a2", "a3", "a4")),
            ("B", ("b1", "b3", "b4", "b2")),
        ),
    )


def run_adversarial_checks() -> None:
    valid = build_fixture()
    require_valid_bigon(valid)

    a, b = valid.crossings
    bad_sign = replace(valid, crossings=(a, replace(b, sign=1)))
    assert any("signs are not opposite" in error for error in validate_bigon(bad_sign))

    bad_over = replace(valid, crossings=(a, replace(b, over_strand="Y")))
    assert any("same strand is not over" in error for error in validate_bigon(bad_over))

    # This rotation remains planar (Euler characteristic 2), but the
    # candidate A--B edges no longer bound a two-edge face.
    nonfacial_b = replace(
        b,
        cyclic_darts=("b1", "b2", "b3", "b4"),
        strand_by_dart=("X", "Y", "X", "Y"),
    )
    nonfacial = replace(
        valid,
        crossings=(a, nonfacial_b),
        rotation=(
            ("A", ("a1", "a2", "a3", "a4")),
            ("B", ("b1", "b2", "b3", "b4")),
        ),
    )
    assert any("no two-edge bigon face" in error
               for error in validate_bigon(nonfacial))


if __name__ == "__main__":
    run_adversarial_checks()
    print("synthetic RII bigon certificate: VALID; 3 adversarial cases rejected")
