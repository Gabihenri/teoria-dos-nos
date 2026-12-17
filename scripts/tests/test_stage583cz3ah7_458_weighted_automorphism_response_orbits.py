import unittest

from scripts.verify_stage583cz3ah7_458_weighted_automorphism_response_orbits import verify


class TestWeightedAutomorphismResponseOrbits(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.result = verify()

    def test_automorphism_orbits_partition_all_edges(self):
        result = self.result
        self.assertEqual(result["vertices"], 8)
        self.assertEqual(result["edges"], 18)
        self.assertGreaterEqual(result["weighted_automorphism_count"], 1)
        self.assertEqual(
            sum(orbit["orbit_size"] for orbit in result["edge_automorphism_orbits"]),
            18,
        )

    def test_each_automorphism_orbit_has_one_numeric_response_class(self):
        for orbit in self.result["edge_automorphism_orbits"]:
            self.assertIsInstance(orbit["numeric_response_class"], int)
        self.assertEqual(
            len({orbit["numeric_response_class"]
                 for orbit in self.result["edge_automorphism_orbits"]}),
            self.result["numeric_response_class_count"],
        )

    def test_numeric_response_classes_are_unions_of_orbits(self):
        self.assertEqual(
            len(self.result["numeric_classes_as_unions_of_automorphism_orbits"]),
            self.result["numeric_response_class_count"],
        )
        self.assertTrue(all(
            row["covered_automorphism_orbits"]
            for row in self.result["numeric_classes_as_unions_of_automorphism_orbits"]
        ))
        self.assertEqual(
            sorted(index
                   for row in self.result["numeric_classes_as_unions_of_automorphism_orbits"]
                   for index in row["covered_automorphism_orbits"]),
            list(range(len(self.result["edge_automorphism_orbits"]))),
        )

    def test_baseline_is_reconstructed(self):
        self.assertEqual(self.result["baseline"]["mst_cost"], 15)
        self.assertEqual(self.result["baseline"]["mst_count"], 2)
        self.assertEqual(self.result["baseline"]["secondary_minimum"], 124)


if __name__ == "__main__":
    unittest.main()
