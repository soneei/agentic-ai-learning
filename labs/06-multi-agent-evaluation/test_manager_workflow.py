import unittest

from manager_workflow import run


class ManagerWorkflowTests(unittest.TestCase):
    def test_normal_path_dispatches_summary_once(self):
        result = run()
        self.assertEqual(result["status"], "completed")
        self.assertEqual(result["retry_count"], 0)
        self.assertIn("manager:dispatch_summary", result["trace"])
        self.assertEqual(result["summary"]["valid_results"], 6)

    def test_retries_only_failed_task(self):
        result = run(failure_plan=["客单价"])
        self.assertEqual(result["status"], "completed")
        self.assertEqual(result["retry_count"], 1)
        self.assertEqual(result["task_attempts"]["榜单"], 1)
        self.assertEqual(result["task_attempts"]["新闻"], 1)
        self.assertEqual(result["task_attempts"]["客单价"], 2)
        self.assertEqual(result["summary"]["valid_results"], 6)

    def test_stops_after_bounded_retry(self):
        result = run(failure_plan=["客单价"], permanent_failure_plan=["客单价"])
        self.assertEqual(result["status"], "partial")
        self.assertEqual(result["unresolved_failures"], ["客单价"])
        self.assertNotIn("manager:dispatch_summary", result["trace"])

    def test_quality_insufficiency_triggers_retry(self):
        result = run(quality_plan=["新闻"])
        self.assertEqual(result["status"], "completed")
        self.assertEqual(result["retry_count"], 1)
        self.assertEqual(result["summary"]["valid_results"], 6)

    def test_manager_trace_contains_decisions(self):
        result = run(failure_plan=["客单价"])
        self.assertGreaterEqual(result["decision_count"], 2)
        self.assertGreater(result["coordination_overhead"], 0)
        self.assertIn("manager:check_results", result["trace"])


if __name__ == "__main__":
    unittest.main()
