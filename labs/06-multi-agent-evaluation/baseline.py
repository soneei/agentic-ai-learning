"""Single-agent baseline for synthetic market research."""

from typing import Dict, List


def run(case: Dict[str, object]) -> Dict[str, object]:
    trace = ["single_agent:inspect_request"]
    if not case.get("question"):
        return {"status": "failed", "component": "single_agent", "reason": "missing_question", "trace": trace}
    trace.append("single_agent:read_evidence")
    evidence = case.get("evidence")
    if not evidence:
        return {"status": "failed", "component": "single_agent", "reason": "missing_evidence", "trace": trace}
    trace.append("single_agent:write_answer")
    answer = {"question": case["question"], "evidence_count": len(evidence), "conclusion": "evidence is sufficient"}
    return {"status": "completed", "answer": answer, "trace": trace}


def run_batch(cases: List[Dict[str, object]]) -> List[Dict[str, object]]:
    return [run(case) for case in cases]
