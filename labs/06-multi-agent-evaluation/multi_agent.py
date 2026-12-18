"""Small deterministic Planner/Researcher/Critic/Synthesizer team."""

from typing import Dict, List


def run(case: Dict[str, object]) -> Dict[str, object]:
    """Run a team with explicit handoff contracts and validation gates."""
    trace = ["planner:decompose_request"]
    question = case.get("question") or case.get("inferred_question")
    if not question:
        return {"status": "failed", "component": "planner", "reason": "missing_question", "trace": trace}
    trace.append("planner→researcher:handoff_question")

    evidence = case.get("evidence") or case.get("fallback_evidence")
    trace.append("researcher:collect_evidence")
    if not evidence:
        return {"status": "failed", "component": "researcher", "reason": "missing_evidence", "trace": trace}
    trace.append("researcher→critic:handoff_evidence")

    trace.append("critic:check_evidence")
    if case.get("evidence_quality") == "low":
        return {"status": "failed", "component": "critic", "reason": "insufficient_evidence", "trace": trace}
    trace.append("critic→synthesizer:validation_passed")
    trace.append("synthesizer:write_answer")
    answer = {"question": question, "evidence_count": len(evidence), "conclusion": "evidence is sufficient"}
    return {"status": "completed", "answer": answer, "trace": trace}


def run_batch(cases: List[Dict[str, object]]) -> List[Dict[str, object]]:
    return [run(case) for case in cases]
