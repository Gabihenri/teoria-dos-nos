import unittest
from dataclasses import replace
from scripts.verify_r3_certificate import (
    Port, Crossing, State, R3Certificate, validate_r3,
)

def fixture():
    ports = (
        Port("p0", "A", 1), Port("p1", "B", 1),
        Port("p2", "C", 1), Port("p3", "A", -1),
        Port("p4", "B", -1), Port("p5", "C", -1),
    )
    before = State(ports, (
        Crossing("xAB", ("A", "B"), "A", 1),
        Crossing("xAC", ("A", "C"), "A", 1),
        Crossing("xBC", ("B", "C"), "B", 1),
    ), (("A", ("xAB", "xAC")), ("B", ("xAB", "xBC")),
        ("C", ("xAC", "xBC"))))
    after = State(ports, (
        Crossing("yBC", ("B", "C"), "B", 1),
        Crossing("yAB", ("A", "B"), "A", 1),
        Crossing("yAC", ("A", "C"), "A", 1),
    ), (("A", ("yAC", "yAB")), ("B", ("yBC", "yAB")),
        ("C", ("yBC", "yAC"))))
    return R3Certificate(before, after, ("A", "B", "C"))

class R3CertificateTests(unittest.TestCase):
    def test_valid_abstract_fixture(self):
        self.assertEqual(validate_r3(fixture()), [])

    def test_cyclic_over_under_is_rejected(self):
        cert = fixture()
        # A>B, B>C, C>A is a genuine cyclic over/under relation.
        ab = cert.before.crossings[0]
        ac = replace(cert.before.crossings[1], over="C")
        bc = replace(cert.before.crossings[2], over="B")
        before = replace(cert.before, crossings=(ab, ac, bc))
        self.assertTrue(any("total height order" in e for e in
                            validate_r3(replace(cert, before=before))))

    def test_boundary_orientation_change_is_rejected(self):
        cert = fixture()
        ports = cert.after.ports[:-1] + (Port("p5", "C", 1),)
        after = replace(cert.after, ports=ports)
        self.assertTrue(any("oriented boundary ports" in e for e in
                            validate_r3(replace(cert, after=after))))

    def test_wrong_crossing_correspondence_sign_is_rejected(self):
        cert = fixture()
        crossings = cert.after.crossings
        bad = replace(crossings[1], sign=-1)
        after = replace(cert.after, crossings=(crossings[0], bad, crossings[2]))
        self.assertTrue(any("changes oriented sign" in e for e in
                            validate_r3(replace(cert, after=after))))

    def test_non_reversed_strandwise_order_is_rejected(self):
        cert = fixture()
        orders = cert.after.crossing_order_by_strand
        bad_after = replace(cert.after, crossing_order_by_strand=(
            ("A", ("yAB", "yAC")), orders[1], orders[2]))
        errors = validate_r3(replace(cert, after=bad_after))
        self.assertTrue(any("must reverse the order" in e for e in errors))

    def test_missing_pairwise_crossing_is_rejected(self):
        cert = fixture()
        before = replace(cert.before, crossings=cert.before.crossings[:2])
        self.assertTrue(any("exactly three crossings" in e for e in
                            validate_r3(replace(cert, before=before))))

if __name__ == "__main__":
    unittest.main()
