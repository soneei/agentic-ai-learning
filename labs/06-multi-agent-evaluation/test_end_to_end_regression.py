import unittest

from end_to_end_regression import run_regression, summarize


class EndToEndRegressionTests(unittest.TestCase):
    def test_all_modes_use_same_normal_fixture_quality(self):
        result = summarize(run_regression())["normal"]
        self.assertAlmostEqual(result["sequential"]["quality"], 2 / 3)
        self.assertEqual(result["sequential"]["quality"], result["parallel"]["quality"])
        self.assertEqual(result["parallel"]["quality"], result["manager"]["quality"])

    def test_parallel_is_faster_and_manager_has_coordination(self):
        result = summarize(run_regression())["normal"]
        self.assertEqual(result["sequential"]["wait_time"], 14.0)
        self.assertEqual(result["parallel"]["wait_time"], 7.0)
        self.assertGreater(result["manager"]["coordination_overhead"], result["parallel"]["coordination_overhead"])

    def test_manager_recovers_without_rerunning_successful_work(self):
        result = summarize(run_regression())["recoverable_failure"]
        self.assertEqual(result["manager"]["status"], "completed")
        self.assertAlmostEqual(result["manager"]["quality"], 2 / 3)

    def test_manager_stops_on_permanent_failure(self):
        result = summarize(run_regression())["permanent_failure"]
        self.assertEqual(result["manager"]["status"], "partial")
        self.assertEqual(result["manager"]["failure_count"], 1)


if __name__ == "__main__":
    unittest.main()
