import math
import unittest

import metrics as m


class MetricsTest(unittest.TestCase):
    def test_ndcg_perfect_and_zero(self):
        q = {"a": 1, "b": 1}
        self.assertAlmostEqual(m.ndcg_at_k(["a", "b", "c"], q), 1.0)
        self.assertEqual(m.ndcg_at_k(["x", "y"], q), 0.0)

    def test_ndcg_known_value(self):
        # ranking c(0), a(1): dcg = 1/log2(3); ideal = 1/log2(2)
        self.assertAlmostEqual(m.ndcg_at_k(["c", "a"], {"a": 1}), 1 / math.log2(3))

    def test_recall_and_mrr(self):
        q = {"a": 1, "b": 1, "c": 0}
        self.assertAlmostEqual(m.recall_at_k(["a", "x", "c"], q, 3), 0.5)
        self.assertAlmostEqual(m.reciprocal_rank(["x", "b"], q), 0.5)
        self.assertEqual(m.reciprocal_rank(["x"], q), 0.0)

    def test_rrf_prefers_docs_in_both_lists(self):
        fused = m.rrf([["a", "b", "c"], ["c", "b", "d"]])
        # b: 1/62+1/62, c: 1/63+1/61 (hơi cao hơn b); a, d chỉ xuất hiện một lần
        self.assertEqual(set(fused[:2]), {"b", "c"})
        self.assertEqual(set(fused), {"a", "b", "c", "d"})

    def test_convex_fusion_extremes(self):
        a = {"x": 1.0, "y": 0.0}
        b = {"x": 0.0, "y": 1.0}
        self.assertEqual(m.convex_fusion(a, b, 1.0)[0], "x")
        self.assertEqual(m.convex_fusion(a, b, 0.0)[0], "y")

    def test_threshold_tradeoff(self):
        tags = [(0.9, True), (0.8, False), (0.4, True), (0.2, False)]
        r = m.threshold_tradeoff(tags, 0.5)
        self.assertEqual(r["auto_applied"], 2)
        self.assertAlmostEqual(r["precision"], 0.5)
        self.assertAlmostEqual(r["coverage"], 0.5)
        self.assertAlmostEqual(r["review_fraction"], 0.5)

    def test_ece_perfectly_calibrated(self):
        tags = [(1.0, True)] * 5 + [(0.0, False)] * 5
        self.assertAlmostEqual(m.expected_calibration_error(tags), 0.0)


if __name__ == "__main__":
    unittest.main()
