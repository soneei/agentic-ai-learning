import unittest

from sequential_parallel import compare, run


class SequentialParallelTests(unittest.TestCase):
    def test_same_quality_on_normal_path(self):
        results = compare()
        self.assertEqual(results["sequential"]["summary"], results["parallel"]["summary"])
        self.assertAlmostEqual(results["sequential"]["summary"]["quality"], 2 / 3)

    def test_parallel_reduces_wait_time_but_adds_coordination(self):
        results = compare()
        self.assertEqual(results["sequential"]["wait_time"], 14.0)
        self.assertEqual(results["parallel"]["wait_time"], 7.0)
        self.assertGreater(results["parallel"]["coordination_overhead"], results["sequential"]["coordination_overhead"])

    def test_both_have_same_business_steps(self):
        results = compare()
        self.assertEqual(results["sequential"]["business_steps"], 4)
        self.assertEqual(results["parallel"]["business_steps"], 4)

    def test_parallel_preserves_independent_successes_when_one_task_fails(self):
        results = compare(failed_task="客单价")
        sequential = results["sequential"]
        parallel = results["parallel"]
        self.assertEqual(sequential["failed_tasks"], ["客单价"])
        self.assertEqual(parallel["failed_tasks"], ["客单价"])
        self.assertEqual(sequential["summary"]["valid_results"], 4)
        self.assertEqual(parallel["summary"]["valid_results"], 4)
        self.assertEqual(sequential["summary"]["total_results"], 6)
        self.assertEqual(parallel["summary"]["total_results"], 6)

    def test_unknown_mode_is_rejected(self):
        with self.assertRaises(ValueError):
            run("manager")


if __name__ == "__main__":
    unittest.main()
