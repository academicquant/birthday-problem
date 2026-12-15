import itertools
import random
import unittest
from fractions import Fraction

from birthday import p_shared, people_needed, p_shares_with_you, expected_shared_pairs, p_within


class Birthday(unittest.TestCase):
    def test_known_values(self):
        self.assertAlmostEqual(float(p_shared(23)), 0.5072972343, places=10)
        self.assertLess(p_shared(22), Fraction(1, 2))
        self.assertEqual(people_needed(), 23)
        self.assertEqual(people_needed(days=366), 23)
        self.assertEqual([people_needed(days=d) for d in (7, 12, 30, 52, 100, 1000)], [4, 5, 7, 9, 13, 38])
        self.assertEqual(p_shared(0), 0)
        self.assertEqual(p_shared(1), 0)
        self.assertEqual(p_shared(366), 1)                 # more people than days
        self.assertEqual(people_needed(1), 366)

    def test_every_assignment_on_small_years(self):
        for days in (2, 3, 4, 5, 6):
            for people in (0, 1, 2, 3, 4, 5):
                all_ways = list(itertools.product(range(days), repeat=people))
                shared = sum(1 for w in all_ways if len(set(w)) < people)
                self.assertEqual(p_shared(people, days), Fraction(shared, len(all_ways)))
                pairs = sum(sum(1 for i, j in itertools.combinations(range(people), 2) if w[i] == w[j]) for w in all_ways)
                self.assertEqual(expected_shared_pairs(people, days), Fraction(pairs, len(all_ways)))
                for gap in (0, 1, 2):
                    near = sum(1 for w in all_ways if any(min((w[i] - w[j]) % days, (w[j] - w[i]) % days) <= gap
                                                          for i, j in itertools.combinations(range(people), 2)))
                    self.assertEqual(p_within(people, gap, days), Fraction(near, len(all_ways)), (days, people, gap))

    def test_gap_zero_is_the_ordinary_problem(self):
        for people in range(0, 60):
            self.assertEqual(p_within(people, 0), p_shared(people))

    def test_sharing_with_you_is_much_rarer(self):
        self.assertAlmostEqual(float(p_shares_with_you(22)), 0.0586, places=4)
        others = next(n for n in range(1, 1000) if p_shares_with_you(n) >= Fraction(1, 2))
        self.assertEqual(others, 253)

    def test_simulation_is_close(self):
        rng = random.Random(4)
        hits = sum(len({rng.randrange(365) for _ in range(23)}) < 23 for _ in range(60_000)) / 60_000
        self.assertAlmostEqual(hits, float(p_shared(23)), delta=0.008)

    def test_bad_input(self):
        with self.assertRaises(ValueError):
            p_shared(-1)
        with self.assertRaises(ValueError):
            people_needed(0)


if __name__ == "__main__":
    unittest.main()
