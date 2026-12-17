import unittest
from scripts.verify_r1_peelability_certificate import (
    R1Removal, R1PeelabilityCertificate, validate_certificate,
)

def removal(cid="c2"):
    return R1Removal(cid, "arc-"+cid, 2, (), (), True, True, True)

def certificate():
    return R1PeelabilityCertificate(
        "D", "c1", ("c1","c2","c3"), (removal("c2"),),
        "host-smoothed", "host-smoothed", ("c3",),
        ("p0+","p1-","p2+","p3-"),
    )

class R1PeelabilityTests(unittest.TestCase):
    def test_accepts_complete_ordered_peeling_certificate(self):
        self.assertEqual(validate_certificate(certificate()), [])

    def test_rejects_disk_boundary_with_wrong_intersection_count(self):
        c=certificate()
        bad=R1Removal("c2","arc-c2",4,(),(),True,True,True)
        self.assertTrue(any("exactly two points" in e for e in validate_certificate(
            R1PeelabilityCertificate(c.diagram_id,c.smoothed_crossing,c.initial_crossings,(bad,),c.final_diagram_id,c.target_diagram_id,c.target_crossings,c.boundary_signature))))

    def test_rejects_interior_crossing(self):
        c=certificate()
        bad=R1Removal("c2","arc-c2",2,("c3",),(),True,True,True)
        self.assertTrue(any("contains crossings" in e for e in validate_certificate(
            R1PeelabilityCertificate(c.diagram_id,c.smoothed_crossing,c.initial_crossings,(bad,),c.final_diagram_id,c.target_diagram_id,c.target_crossings,c.boundary_signature))))

    def test_rejects_interior_arc(self):
        c=certificate()
        bad=R1Removal("c2","arc-c2",2,(),("arc-x",),True,True,True)
        self.assertTrue(any("additional diagram arcs" in e for e in validate_certificate(
            R1PeelabilityCertificate(c.diagram_id,c.smoothed_crossing,c.initial_crossings,(bad,),c.final_diagram_id,c.target_diagram_id,c.target_crossings,c.boundary_signature))))

    def test_rejects_nonlocal_move(self):
        c=certificate()
        bad=R1Removal("c2","arc-c2",2,(),(),False,True,True)
        self.assertTrue(any("local Reidemeister-I" in e for e in validate_certificate(
            R1PeelabilityCertificate(c.diagram_id,c.smoothed_crossing,c.initial_crossings,(bad,),c.final_diagram_id,c.target_diagram_id,c.target_crossings,c.boundary_signature))))

    def test_rejects_orientation_change(self):
        c=certificate()
        bad=R1Removal("c2","arc-c2",2,(),(),True,True,False)
        self.assertTrue(any("orientation" in e for e in validate_certificate(
            R1PeelabilityCertificate(c.diagram_id,c.smoothed_crossing,c.initial_crossings,(bad,),c.final_diagram_id,c.target_diagram_id,c.target_crossings,c.boundary_signature))))

    def test_rejects_removal_of_smoothed_crossing(self):
        c=certificate()
        bad=R1Removal("c1","arc-c1",2,(),(),True,True,True)
        self.assertTrue(any("smoothed crossing cannot" in e for e in validate_certificate(
            R1PeelabilityCertificate(c.diagram_id,c.smoothed_crossing,c.initial_crossings,(bad,),c.final_diagram_id,c.target_diagram_id,("c3",),c.boundary_signature))))

    def test_rejects_duplicate_crossing_removal(self):
        c=certificate()
        bads=(removal("c2"),removal("c2"))
        self.assertTrue(any("more than once" in e for e in validate_certificate(
            R1PeelabilityCertificate(c.diagram_id,c.smoothed_crossing,c.initial_crossings,bads,c.final_diagram_id,c.target_diagram_id,(),c.boundary_signature))))

    def test_rejects_wrong_final_crossing_set(self):
        c=certificate()
        bad=R1PeelabilityCertificate(c.diagram_id,c.smoothed_crossing,c.initial_crossings,c.removals,c.final_diagram_id,c.target_diagram_id,("c3","c4"),c.boundary_signature)
        self.assertTrue(any("crossing set" in e for e in validate_certificate(bad)))

    def test_rejects_unidentified_target_diagram(self):
        c=certificate()
        bad=R1PeelabilityCertificate(c.diagram_id,c.smoothed_crossing,c.initial_crossings,c.removals,"unknown",c.target_diagram_id,c.target_crossings,c.boundary_signature)
        self.assertTrue(any("not identified" in e for e in validate_certificate(bad)))

    def test_rejects_invalid_boundary(self):
        c=certificate()
        bad=R1PeelabilityCertificate(c.diagram_id,c.smoothed_crossing,c.initial_crossings,c.removals,c.final_diagram_id,c.target_diagram_id,c.target_crossings,("p0+","p1-"))
        self.assertTrue(any("four distinct ports" in e for e in validate_certificate(bad)))

if __name__ == "__main__":
    unittest.main()
