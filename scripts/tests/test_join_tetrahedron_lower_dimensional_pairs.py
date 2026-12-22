import unittest
from fractions import Fraction as F
from scripts.audit_join_tetrahedron_lower_dimensional_pairs import audit_lower_dimensional_tetrahedron_pairs, _fm_feasible, _fm_solution, collect_feature_separation_certificates

class TestLowerDimensionalTetrahedronPairs(unittest.TestCase):
    def test_shared_edge_strict_separator(self):
        pts={0:(F(0),F(0),F(0)),1:(F(1),F(0),F(0)),
             2:(F(0),F(1),F(1)),3:(F(0),F(2),F(1)),
             4:(F(0),F(-1),F(-1)),5:(F(0),F(-2),F(-1))}
        r=audit_lower_dimensional_tetrahedron_pairs(((0,1,2,3),(0,1,4,5)),pts)
        self.assertTrue(r.all_pairs_certified,r.errors)
        self.assertEqual(r.edge_pairs_certified,1)

    def test_shared_vertex_strict_separator(self):
        pts={0:(F(0),F(0),F(0)),
             1:(F(1),F(0),F(0)),2:(F(0),F(1),F(0)),3:(F(0),F(0),F(1)),
             4:(F(-1),F(0),F(0)),5:(F(0),F(-1),F(0)),6:(F(0),F(0),F(-1))}
        r=audit_lower_dimensional_tetrahedron_pairs(((0,1,2,3),(0,4,5,6)),pts)
        self.assertTrue(r.all_pairs_certified,r.errors)
        self.assertEqual(r.vertex_pairs_certified,1)

    def test_disjoint_tetrahedra_sat_separator(self):
        pts={0:(F(0),F(0),F(0)),1:(F(0),F(1),F(0)),2:(F(0),F(0),F(1)),3:(F(0),F(1),F(1)),
             4:(F(3),F(0),F(0)),5:(F(3),F(1),F(0)),6:(F(3),F(0),F(1)),7:(F(3),F(1),F(1))}
        r=audit_lower_dimensional_tetrahedron_pairs(((0,1,2,3),(4,5,6,7)),pts)
        self.assertTrue(r.all_pairs_certified,r.errors)
        self.assertEqual(r.disjoint_pairs_certified,1)


    def test_exact_fourier_motzkin_feasible_and_infeasible(self):
        self.assertTrue(_fm_feasible(((F(1),F(0),F(0),F(1)),(F(0),F(1),F(0),F(1)),(F(0),F(0),F(1),F(1)))))
        self.assertFalse(_fm_feasible(((F(1),F(0),F(0),F(1)),(F(-1),F(0),F(0),F(1)))))

    def test_fourier_motzkin_returns_verifiable_rational_solution(self):
        system=((F(1),F(0),F(0),F(1)),(F(0),F(1),F(0),F(1)),(F(0),F(0),F(1),F(1)))
        solution=_fm_solution(system)
        self.assertIsNotNone(solution)
        self.assertTrue(all(sum(row[i]*solution[i] for i in range(3))>=row[3] for row in system))
    def test_feature_certificates_include_exact_normal(self):
        pts={0:(F(0),F(0),F(0)),1:(F(1),F(0),F(0)),
             2:(F(0),F(1),F(1)),3:(F(0),F(2),F(1)),
             4:(F(0),F(-1),F(-1)),5:(F(0),F(-2),F(-1))}
        certs=collect_feature_separation_certificates(((0,1,2,3),(0,1,4,5)),pts)
        self.assertEqual(len(certs),1)
        cert=certs[0]
        self.assertEqual(cert.shared_vertices,(0,1))
        self.assertEqual(sum(cert.normal[i]*(pts[1][i]-pts[0][i]) for i in range(3)),F(0))
        self.assertTrue(all(sum(cert.normal[i]*(pts[v][i]-pts[0][i]) for i in range(3))>0 for v in (2,3)))
        self.assertTrue(all(sum(cert.normal[i]*(pts[v][i]-pts[0][i]) for i in range(3))<0 for v in (4,5)))
    def test_touching_without_strict_certificate_is_inconclusive(self):
        pts={0:(F(0),F(0),F(0)),1:(F(1),F(0),F(0)),2:(F(0),F(1),F(0)),3:(F(0),F(0),F(1)),
             4:(F(1),F(1),F(1)),5:(F(2),F(1),F(1)),6:(F(1),F(2),F(1))}
        r=audit_lower_dimensional_tetrahedron_pairs(((0,1,2,3),(0,4,5,6)),pts)
        self.assertFalse(r.all_pairs_certified)

if __name__=="__main__":
    unittest.main()
