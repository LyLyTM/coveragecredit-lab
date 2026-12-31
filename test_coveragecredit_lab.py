"""Test census arXiv:2612.48111 — chạy: python3 -m unittest -v"""
import unittest
from fractions import Fraction

from coveragecredit_lab import (
    BRANCH_HOTPOT, BRANCH_LAYOUT, PAIRS, PANELS, PREF_PCT, PRODUCTS,
    SCORABLE, STOP_CONSTRUCTED, STOP_W01,
    branch_weight_bounds, paired_gain_p_range, point_drop_counts,
    preference_pairs, rounds_to, sign_test_p, smallest_denominator, wilson,
)


class TestStopping(unittest.TestCase):
    def test_zero_of_279_wilson_upper(self):
        lo, hi = wilson(0, PRODUCTS)
        self.assertAlmostEqual(lo, 0.0, places=6)
        self.assertAlmostEqual(hi, 1.36, places=2)

    def test_constructed_rate(self):
        self.assertAlmostEqual(STOP_CONSTRUCTED / PRODUCTS * 100, 16.85, places=2)
        lo, hi = wilson(STOP_CONSTRUCTED, PRODUCTS)
        self.assertAlmostEqual(lo, 12.91, places=2)
        self.assertAlmostEqual(hi, 21.68, places=2)

    def test_w01_range_rates(self):
        rates = [k / PRODUCTS * 100 for k in STOP_W01]
        self.assertAlmostEqual(rates[0], 19.00, places=2)
        self.assertAlmostEqual(rates[-1], 19.71, places=2)

    def test_gain_over_constructed(self):
        self.assertEqual([k - STOP_CONSTRUCTED for k in STOP_W01], [6, 7, 8])

    def test_mcnemar_depends_on_unreported_crosstab(self):
        # Cùng hai biên 47 -> 53..55, p chạy từ có ý nghĩa tới không,
        # tùy bảng chéo mà abstract không in.
        for k2, p_best in zip(STOP_W01, (0.03125, 0.015625, 0.0078125)):
            lo, hi, dmin, dmax = paired_gain_p_range(STOP_CONSTRUCTED, k2, PRODUCTS)
            self.assertAlmostEqual(lo, p_best, places=4)
            self.assertGreater(hi, 0.48)
            self.assertEqual(dmin, k2 - STOP_CONSTRUCTED)


class TestPreference(unittest.TestCase):
    def test_smallest_denominator(self):
        self.assertEqual(smallest_denominator(PREF_PCT), (103, 155))

    def test_pairs_census(self):
        pairs = preference_pairs()
        self.assertEqual(len(pairs), 148)
        ns = [n for _, n in pairs]
        self.assertEqual(min(ns), 155)
        self.assertEqual(max(ns), PAIRS)

    def test_pooled_over_540_is_359(self):
        self.assertTrue(rounds_to(359, PAIRS, PREF_PCT))
        self.assertFalse(rounds_to(358, PAIRS, PREF_PCT))
        self.assertFalse(rounds_to(360, PAIRS, PREF_PCT))

    def test_ties_can_hide_up_to_385_pairs(self):
        # Mẫu số non-tie nhỏ nhất khả thi là 155 nên tối đa 385/540
        # cặp hòa bị loại mà abstract không hề nhắc số tie.
        self.assertEqual(PAIRS - 155, 385)


class TestLowPanel(unittest.TestCase):
    def test_excluded_products(self):
        self.assertEqual(PRODUCTS - SCORABLE, 43)
        self.assertAlmostEqual(43 / PRODUCTS * 100, 15.41, places=2)

    def test_386_impossible_per_product_possible_per_panel(self):
        counts = point_drop_counts(Fraction(386, 100),
                                   (SCORABLE, PANELS * SCORABLE))
        self.assertEqual(counts[SCORABLE], [])
        self.assertEqual(counts[PANELS * SCORABLE], [82])

    def test_146_also_per_panel(self):
        counts = point_drop_counts(Fraction(146, 100),
                                   (SCORABLE, PANELS * SCORABLE))
        self.assertEqual(counts[SCORABLE], [])
        self.assertEqual(counts[PANELS * SCORABLE], [31])

    def test_w05_gain_is_2_64x_w01(self):
        self.assertAlmostEqual(3.86 / 1.46, 2.64, places=2)


class TestBranchAndSigns(unittest.TestCase):
    def test_branch_102_forces_dominant_weight(self):
        lo, hi = branch_weight_bounds(BRANCH_LAYOUT[0])
        self.assertAlmostEqual(lo, 0.9804, places=4)
        self.assertAlmostEqual(hi, 0.9901, places=4)

    def test_hotpot_branch_fall(self):
        start, end = (float(x) for x in BRANCH_HOTPOT)
        self.assertAlmostEqual((start - end) / start * 100, 24.39, places=2)

    def test_sign_tests(self):
        self.assertEqual(sign_test_p(3, 3), 0.125)   # 3 so sánh ghép seed
        self.assertEqual(sign_test_p(4, 4), 0.0625)  # nếu reviewer 4 seed


if __name__ == "__main__":
    unittest.main()
