import unittest

from component_optimization import component_eval, end_to_end_eval


class ComponentOptimizationTests(unittest.TestCase):
    def test_top_k_four_has_high_precision(self):
        result = component_eval(4)["metrics"]
        self.assertEqual(result["tp"], 4)
        self.assertAlmostEqual(result["precision"], 1.0)
        self.assertAlmostEqual(result["recall"], 4 / 6)
        self.assertAlmostEqual(result["f1"], 0.8)

    def test_top_k_ten_balances_less_well(self):
        result = component_eval(10)["metrics"]
        self.assertEqual(result["tp"], 4)
        self.assertAlmostEqual(result["precision"], 0.4)
        self.assertAlmostEqual(result["recall"], 4 / 6)
        self.assertAlmostEqual(result["f1"], 0.5)

    def test_top_k_twenty_maximizes_recall_but_adds_noise(self):
        result = component_eval(20)["metrics"]
        self.assertEqual(result["tp"], 6)
        self.assertAlmostEqual(result["precision"], 0.3)
        self.assertAlmostEqual(result["recall"], 1.0)
        self.assertAlmostEqual(result["f1"], 6 / 13)

    def test_end_to_end_records_noise_and_latency(self):
        narrow = end_to_end_eval(4)
        broad = end_to_end_eval(20)
        self.assertLess(narrow["noise_items"], broad["noise_items"])
        self.assertLess(narrow["latency_units"], broad["latency_units"])
        self.assertEqual(broad["covered_facts"], 6)

    def test_unknown_top_k_is_rejected(self):
        with self.assertRaises(ValueError):
            component_eval(8)


if __name__ == "__main__":
    unittest.main()
