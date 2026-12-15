#!/usr/bin/env python3
"""Focused regression tests for exact cyclic-profile cache reuse (Stage 480)."""
import unittest
from unittest.mock import patch

import borromean_stage480_one_step_braid_rewrites as stage


class CyclicProfileCacheTests(unittest.TestCase):
    def run_case(self, word):
        calls = []

        def fake_run_profile(strands, rotated):
            calls.append(tuple(rotated))
            return {}, [{"word": tuple(rotated)}]

        def fake_objective(layers):
            # Deterministic profile value depending on the exact rotation.
            return [sum((i + 1) * (g + 1) * sign
                        for i, (g, sign) in enumerate(layers[0]["word"]))]

        with patch.object(stage, "run_profile", side_effect=fake_run_profile), \
             patch.object(stage, "objective", side_effect=fake_objective):
            base_polynomial = {}
            cache = {}
            best, cuts, evaluations = stage.profile_best(
                2, tuple(word), tuple(), base_polynomial, cache
            )
            return calls, best, cuts, evaluations, cache

    def test_periodic_word_profiles_only_distinct_rotations(self):
        a, b = (0, 1), (0, -1)
        word = (a, b, a, b)
        calls, best, cuts, evaluations, cache = self.run_case(word)
        self.assertEqual(len(set(calls)), 2)
        self.assertEqual(len(calls), 2)
        self.assertEqual(evaluations, 2)
        self.assertEqual(cuts, len(word))
        self.assertEqual(len(cache[(2, stage.cyclic_key(word))]), 2)
        self.assertIsNotNone(best)

    def test_aperiodic_word_profiles_every_rotation(self):
        word = ((0, 1), (0, -1), (0, 1))
        calls, best, cuts, evaluations, cache = self.run_case(word)
        self.assertEqual(len(set(calls)), len(word))
        self.assertEqual(len(calls), len(word))
        self.assertEqual(evaluations, len(word))
        self.assertEqual(cuts, len(word))
        self.assertIsNotNone(best)


    def test_cached_profiles_match_independent_dp_for_every_rotation(self):
        word = ((0, 1), (0, -1), (0, 1), (0, -1))
        base_polynomial, _ = stage.run_profile(2, word)
        cache = {}
        _, cuts, evaluations = stage.profile_best(
            2, word, tuple(), base_polynomial, cache
        )
        canonical = stage.cyclic_key(word)
        cached = cache[(2, canonical)]
        independent = {}
        for shift in range(len(canonical)):
            rotated = canonical[shift:] + canonical[:shift]
            if rotated not in independent:
                _, layers = stage.run_profile(2, rotated)
                independent[rotated] = list(stage.objective(layers))
        self.assertEqual(cached, independent)
        self.assertEqual(evaluations, len(independent))
        self.assertEqual(cuts, len(word))

    def test_cached_second_lookup_performs_no_new_dp(self):
        word = ((0, 1), (0, -1), (0, 1), (0, -1))
        calls = []

        def fake_run_profile(strands, rotated):
            calls.append(tuple(rotated))
            return {}, [{"word": tuple(rotated)}]

        with patch.object(stage, "run_profile", side_effect=fake_run_profile), \
             patch.object(stage, "objective", side_effect=lambda layers: [len(layers[0]["word"])]):
            cache = {}
            base = tuple(word)
            stage.profile_best(2, base, tuple(), {}, cache)
            first_count = len(calls)
            _, _, second_evaluations = stage.profile_best(2, base, tuple(), {}, cache)
        self.assertEqual(first_count, 2)
        self.assertEqual(len(calls), first_count)
        self.assertEqual(second_evaluations, 0)


if __name__ == "__main__":
    unittest.main()
