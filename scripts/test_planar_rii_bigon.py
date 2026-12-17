#!/usr/bin/env python3
"""Adversarial tests for the synthetic planar RII bigon verifier.

The fixture is combinatorial and auxiliary; it is not a transcription of G2.
"""
import unittest
from dataclasses import replace

from demo_auxiliary_rii_bigon import build_fixture
from verify_planar_rii_bigon import validate_bigon


class PlanarBigonVerifierTests(unittest.TestCase):
    def test_synthetic_reference_certificate_passes(self):
        self.assertEqual(validate_bigon(build_fixture()), [])

    def test_non_certificate_object_is_rejected(self):
        self.assertTrue(validate_bigon({"rotation": []}))

    def test_malformed_edge_pair_is_rejected_without_crashing(self):
        cert = replace(build_fixture(), edge_pairs=(("a1",),))
        self.assertTrue(any("pair two distinct" in e for e in validate_bigon(cert)))

    def test_duplicate_rotation_dart_is_rejected(self):
        cert = build_fixture()
        rotation = (("A", ("a1", "a2", "a3", "a4")),
                    ("B", ("b1", "b1", "b3", "b4")))
        cert = replace(cert, rotation=rotation)
        self.assertTrue(any("more than once" in e for e in validate_bigon(cert)))

    def test_missing_rotation_dart_is_rejected(self):
        cert = build_fixture()
        rotation = (("A", ("a1", "a2", "a3", "a4")),
                    ("B", ("b1", "b3", "b4")))
        cert = replace(cert, rotation=rotation)
        self.assertTrue(any("every paired dart" in e for e in validate_bigon(cert)))

    def test_unhashable_crossing_dart_is_rejected_without_crashing(self):
        cert = build_fixture()
        a, b = cert.crossings
        cert = replace(cert, crossings=(replace(a, cyclic_darts=([], "a2", "a3", "a4")), b))
        self.assertTrue(any("cyclic_darts" in e for e in validate_bigon(cert)))

    def test_boolean_crossing_sign_is_not_accepted_as_integer(self):
        cert = build_fixture()
        a, b = cert.crossings
        cert = replace(cert, crossings=(replace(a, sign=True), b))
        self.assertTrue(any("integer +1 or -1" in e for e in validate_bigon(cert)))

    def test_crossing_cyclic_order_must_match_rotation_order(self):
        cert = build_fixture()
        a, b = cert.crossings
        altered = replace(a, cyclic_darts=("a1", "a3", "a2", "a4"))
        cert = replace(cert, crossings=(altered, b))
        self.assertTrue(any("cyclic_darts order" in e for e in validate_bigon(cert)))

    def test_cyclic_shift_of_rotation_order_is_accepted(self):
        cert = build_fixture()
        a, b = cert.crossings
        shifted = replace(
            a,
            cyclic_darts=("a2", "a3", "a4", "a1"),
            strand_by_dart=("Y", "X", "Y", "X"),
        )
        cert = replace(cert, crossings=(shifted, b))
        self.assertEqual(validate_bigon(cert), [])

    def test_malformed_rotation_row_is_rejected_without_crashing(self):
        cert = replace(build_fixture(), rotation=(("A", ("a1", "a2", "a3", "a4")), None))
        self.assertTrue(any("rotation row" in e for e in validate_bigon(cert)))


    def test_reversal_of_cyclic_order_is_rejected(self):
        cert = build_fixture()
        a, b = cert.crossings
        reversed_order = replace(
            a,
            cyclic_darts=tuple(reversed(a.cyclic_darts)),
            strand_by_dart=tuple(reversed(a.strand_by_dart)),
        )
        cert = replace(cert, crossings=(reversed_order, b))
        self.assertTrue(any("cyclic_darts order" in e for e in validate_bigon(cert)))

    def test_cyclic_shift_without_matching_strand_labels_is_rejected(self):
        cert = build_fixture()
        a, b = cert.crossings
        shifted_only = replace(a, cyclic_darts=("a2", "a3", "a4", "a1"))
        cert = replace(cert, crossings=(shifted_only, b))
        self.assertTrue(any("opposite darts" in e for e in validate_bigon(cert)))


if __name__ == "__main__":
    unittest.main(verbosity=2)
