#!/usr/bin/env python3
"""Minimal synthetic fixture for the planar RII verifier.

This is an auxiliary combinatorial test map, NOT a transcription of Carmi–Cohen
G1 and NOT a knot-diagram model for the residual block Z.
"""
from verify_planar_rii_bigon import Crossing, BigonCertificate, require_valid_bigon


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


if __name__ == "__main__":
    require_valid_bigon(build_fixture())
    print("synthetic RII bigon certificate: VALID")
