"""Compare both workflows using explicit denominators and failure attribution."""

from collections import Counter
from typing import Dict, List

from baseline import run as baseline_run
from multi_agent import run as team_run


def cases() -> List[Dict[str, object]]:
    return [
        {"name": "normal_a", "question": "Which segment grew?", "evidence": ["revenue table"], "should_succeed": True},
        {"name": "normal_b", "question": "What changed?", "evidence": ["trend table", "margin table"], "should_succeed": True},
        {"name": "missing_question", "evidence": ["table"], "inferred_question": "Summarize the table", "should_succeed": True},
        {"name": "missing_evidence", "question": "Explain the trend", "evidence": [], "fallback_evidence": ["verified trend table"], "should_succeed": True},
        {"name": "low_quality", "question": "Explain the trend", "evidence": ["unverified note"], "evidence_quality": "low", "should_succeed": False},
    ]


def summarize(results: List[Dict[str, object]], test_cases: List[Dict[str, object]]) -> Dict[str, object]:
    unexpected = [r for r, c in zip(results, test_cases) if c["should_succeed"] and r["status"] != "completed"]
    completed = sum(r["status"] == "completed" for r in results)
    expected_success = sum(c["should_succeed"] for c in test_cases)
    by_component = Counter(r.get("component", "unknown") for r in unexpected)
    return {
        "total_cases": len(results),
        "expected_success_count": expected_success,
        "completed_count": completed,
        "success_rate": completed / len(results) if results else 0.0,
        "unexpected_failure_count": len(unexpected),
        "unexpected_failure_rate": len(unexpected) / expected_success if expected_success else 0.0,
        "average_steps": sum(len(r["trace"]) for r in results) / len(results) if results else 0.0,
        "component_attribution": dict(by_component),
        "component_share": {k: v / len(unexpected) for k, v in by_component.items()} if unexpected else {},
    }


def compare() -> Dict[str, object]:
    test_cases = cases()
    return {"baseline": summarize([baseline_run(c) for c in test_cases], test_cases), "multi_agent": summarize([team_run(c) for c in test_cases], test_cases)}


if __name__ == "__main__":
    comparison = compare()
    for name, result in comparison.items():
        print(name)
        for key, value in result.items():
            print(f"  {key}: {value}")
