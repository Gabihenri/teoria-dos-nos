import unittest

from scripts.audit_global_disk_planarity_after_patch import audit_global_disk_planarity_after_patch
from scripts.verify_oriented_tangle_transcription import Crossing
from scripts.tests.test_oriented_tangle_transcription import valid, with_k5_ribbon_component


class TestGlobalPatchPlanarityAudit(unittest.TestCase):
    def replacement(self):
        return (Crossing("c2", ("e", "f", "g", "h"), ("e", "g"), -1),)

    def test_accepts_planar_post_splice_rotation_system(self):
        result = audit_global_disk_planarity_after_patch(
            valid(), ("c1",), self.replacement(), (), ("a", "e")
        )
        self.assertTrue(result.is_globally_disk_planar, result)
        self.assertEqual(result.planarity_errors, ())
        self.assertIsNotNone(result.candidate_tangle)

    def test_rejects_nonplanar_exterior_component_after_valid_local_gluing(self):
        result = audit_global_disk_planarity_after_patch(
            with_k5_ribbon_component(), ("base",), self.replacement(), (), ("a", "e")
        )
        self.assertIsNotNone(result.candidate_tangle)
        self.assertFalse(result.combinatorial_errors)
        self.assertFalse(result.is_globally_disk_planar)
        self.assertTrue(any("genus 2" in error for error in result.planarity_errors), result)

    def test_rejects_local_gluing_before_global_planarity(self):
        result = audit_global_disk_planarity_after_patch(
            valid(), ("c1",), self.replacement(), (), ("missing", "e")
        )
        self.assertIsNone(result.candidate_tangle)
        self.assertTrue(result.combinatorial_errors)
        self.assertEqual(result.planarity_errors, ())


if __name__ == "__main__":
    unittest.main()
