import unittest

from baseline import run as baseline_run
from evaluation import cases, compare, summarize
from multi_agent import run as team_run


class MultiAgentEvaluationTests(unittest.TestCase):
    def test_same_dataset_and_success_cases(self):
        test_cases = cases()
        baseline = [baseline_run(c) for c in test_cases]
        team = [team_run(c) for c in test_cases]
        self.assertEqual(len(baseline), len(team))
        self.assertEqual(sum(c["should_succeed"] for c in test_cases), 4)

    def test_baseline_metrics(self):
        result = compare()["baseline"]
        self.assertEqual(result["total_cases"], 5)
        self.assertEqual(result["completed_count"], 3)
        self.assertAlmostEqual(result["success_rate"], 0.6)
        self.assertAlmostEqual(result["unexpected_failure_rate"], 1 / 2)
        self.assertEqual(result["component_attribution"], {"single_agent": 2})

    def test_multi_agent_metrics_and_attribution(self):
        result = compare()["multi_agent"]
        self.assertEqual(result["completed_count"], 4)
        self.assertAlmostEqual(result["unexpected_failure_rate"], 0.0)
        self.assertEqual(result["component_attribution"], {})
        self.assertEqual(result["component_share"], {})

    def test_team_has_more_trace_steps(self):
        test_cases = cases()
        base = summarize([baseline_run(c) for c in test_cases], test_cases)
        team = summarize([team_run(c) for c in test_cases], test_cases)
        self.assertGreater(team["average_steps"], base["average_steps"])

    def test_handoffs_and_validation_are_visible(self):
        result = team_run(cases()[0])
        self.assertIn("planner→researcher:handoff_question", result["trace"])
        self.assertIn("critic→synthesizer:validation_passed", result["trace"])



if __name__ == "__main__":
    unittest.main()
