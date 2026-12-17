import unittest

from scripts.verify_residual_twist_pd_fixtures import load_fixture, validate_all


class ResidualTwistPDFixtureTests(unittest.TestCase):
    def test_five_external_diagrams_are_structurally_valid(self):
        results = validate_all()
        self.assertEqual([length for length, _ in results], [1, 3, 5, 7, 23])
        self.assertTrue(all(not errors for _, errors in results), results)

    def test_length_23_fixture_has_25_crossings_and_one_component(self):
        cases = load_fixture()['cases']
        case = next(item for item in cases if item['L'] == 23)
        self.assertEqual(case['crossing_count'], 25)
        self.assertEqual(case['component_count'], 1)
        self.assertEqual(len(case['pd_one_based']), 25)

    def test_fixture_provenance_is_explicitly_external(self):
        fixture = load_fixture()
        self.assertIn('not rerun by this repository', fixture['provenance']['status'])


if __name__ == '__main__':
    unittest.main()
