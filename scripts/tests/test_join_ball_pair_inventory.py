import unittest
from fractions import Fraction as F
from scripts.verify_join_ball_arc_map import JoinBallMapCertificate
from scripts.verify_join_ball_geometric_anchors import JoinBallGeometricAnchorCertificate
from scripts.audit_join_ball_pair_inventory import audit_join_ball_pair_inventory, summarize_join_ball_pair_inventory, _disjoint_pair_certified, _strict_separating_axis, verify_separation_witness, audit_separation_witness_coverage

class TestJoinBallPairInventory(unittest.TestCase):
    def certificate(self):
        source=(0,1,2,3,4,5); target=(0,11,12,13,14,5); circle=(20,21,22)
        comb=JoinBallMapCertificate(source,target,circle,target+circle)
        a=(F(-1,2),F(3,2),F(0)); b=(F(5,2),F(1),F(2))
        src=tuple(tuple(a[k]+F(i,5)*(b[k]-a[k]) for k in range(3)) for i in range(6))
        dst=(a,(F(0),F(2),F(1)),(F(2),F(0),F(1)),(F(0),F(0),F(0)),(F(2),F(2),F(-1)),b)
        circle_pts=((F(0),F(0),F(4)),(F(1),F(2),F(5)),(F(-2),F(1),F(6)))
        return JoinBallGeometricAnchorCertificate(comb,src,dst,circle_pts)

    def test_complete_pair_counts_are_105_per_complex(self):
        report=audit_join_ball_pair_inventory(self.certificate())
        self.assertEqual(len(report.source.records),105)
        self.assertEqual(len(report.target.records),105)
        for inventory in (report.source,report.target):
            self.assertEqual(sum(inventory.counts.values()),105)
            self.assertEqual(set(inventory.counts),{'face','edge','vertex','disjoint'})

    def test_every_emitted_normal_is_directly_verified(self):
        report=audit_join_ball_pair_inventory(self.certificate())
        for inventory in (report.source,report.target):
            for record in inventory.records:
                if record.normal is not None:
                    self.assertTrue(record.certified,record.reason)
                    self.assertTrue(all(isinstance(x,F) for x in record.normal))

    def test_unresolved_disjoint_pairs_report_projection_diagnostics(self):
        report=audit_join_ball_pair_inventory(self.certificate())
        unresolved=[r for r in report.source.unresolved+report.target.unresolved if r.kind=='disjoint']
        for record in unresolved:
            self.assertIn('zero-margin axes',record.reason)
            self.assertIn('overlapping axes',record.reason)
    def test_unresolved_pairs_are_not_promoted(self):
        report=audit_join_ball_pair_inventory(self.certificate())
        self.assertGreater(len(report.source.unresolved),0)
        self.assertGreater(len(report.target.unresolved),0)
        self.assertFalse(report.all_pairs_certified)


    def test_shared_face_edge_vertex_pairs_are_checked_by_exact_extreme_points(self):
        report=audit_join_ball_pair_inventory(self.certificate())
        shared=[r for inv in (report.source,report.target) for r in inv.records if r.kind in ('face','edge','vertex')]
        self.assertTrue(shared)
        for record in shared:
            if record.certified:
                self.assertTrue(record.intersection_vertices)
                self.assertTrue(all(record.intersection_status=='intersecting' for _ in (0,)))


    def test_global_summary_accounts_for_all_210_pairs(self):
        report=audit_join_ball_pair_inventory(self.certificate())
        summary=summarize_join_ball_pair_inventory(report)
        self.assertEqual(summary["source"].total,105)
        self.assertEqual(summary["target"].total,105)
        self.assertEqual(sum(n for _,n in summary["source"].by_kind),105)
        self.assertEqual(sum(n for _,n in summary["target"].by_kind),105)
        self.assertEqual(sum(n for _,n in summary["source"].certified_by_kind)+len(summary["source"].unresolved_pairs),105)
        self.assertEqual(sum(n for _,n in summary["target"].certified_by_kind)+len(summary["target"].unresolved_pairs),105)


    def test_sat_and_barycentric_disagreement_is_never_certified(self):
        self.assertFalse(_disjoint_pair_certified(True,True))
        self.assertFalse(_disjoint_pair_certified(False,False))
        self.assertFalse(_disjoint_pair_certified(False,True))
        self.assertTrue(_disjoint_pair_certified(True,False))


    def test_strict_separator_returns_exact_positive_gap(self):
        left=(0,1,2,3); right=(4,5,6,7)
        points={
            0:(F(0),F(0),F(0)),1:(F(1),F(0),F(0)),
            2:(F(0),F(1),F(0)),3:(F(0),F(0),F(1)),
            4:(F(3),F(0),F(0)),5:(F(4),F(0),F(0)),
            6:(F(3),F(1),F(0)),7:(F(3),F(0),F(1)),
        }
        result=_strict_separating_axis(left,right,points)
        self.assertIsNotNone(result)
        axis,gap=result
        self.assertGreater(gap,0)
        pa=[sum(points[v][k]*axis[k] for k in range(3)) for v in left]
        pb=[sum(points[v][k]*axis[k] for k in range(3)) for v in right]
        self.assertTrue(max(pa)<min(pb) or max(pb)<min(pa))


    def test_every_certified_disjoint_pair_has_recomputable_axis_and_margin(self):
        cert=self.certificate()
        coverage=audit_separation_witness_coverage(cert)
        self.assertTrue(coverage.complete,coverage.errors)
        report=audit_join_ball_pair_inventory(cert)
        for inv in (report.source,report.target):
            for record in inv.records:
                if record.kind=="disjoint" and record.certified:
                    self.assertIsNotNone(record.normal)
                    self.assertIsNotNone(record.separation_gap)
                    self.assertGreater(record.separation_gap,0)

if __name__=='__main__': unittest.main()