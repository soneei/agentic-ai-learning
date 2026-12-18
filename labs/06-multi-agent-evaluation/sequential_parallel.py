"""Minimal Sequential vs Parallel experiment for Module 6.

Synthetic only: no network calls and no real waiting. The duration field is
accumulated according to dependency structure so the comparison is reproducible.
"""

from copy import deepcopy


TASKS = (
    {"id": "榜单", "duration": 3.0, "results": ["榜单-有效1", "榜单-有效2", "榜单-噪声"], "valid": 2},
    {"id": "新闻", "duration": 5.0, "results": ["新闻-有效1", "新闻-有效2", "新闻-噪声"], "valid": 2},
    {"id": "客单价", "duration": 4.0, "results": ["客单价-有效1", "客单价-有效2", "客单价-噪声"], "valid": 2},
)
SUMMARY_DURATION = 2.0


def fixed_tasks(failed_task=None):
    """Return identical synthetic inputs for each run."""
    tasks = deepcopy(TASKS)
    if failed_task:
        for task in tasks:
            if task["id"] == failed_task:
                task["failed"] = True
                task["results"] = []
                task["valid"] = 0
    return tasks


def _summarize(completed_tasks):
    results = [item for task in completed_tasks for item in task["results"]]
    valid = sum(task["valid"] for task in completed_tasks)
    return {
        "valid_results": valid,
        "total_results": len(results),
        "quality": valid / len(results) if results else 0.0,
    }


def run(mode, failed_task=None):
    """Run one deterministic schedule and return comparable metrics."""
    if mode not in {"sequential", "parallel"}:
        raise ValueError("mode must be sequential or parallel")

    tasks = fixed_tasks(failed_task)
    trace = []
    completed = []
    failed = []

    if mode == "sequential":
        for task in tasks:
            trace.append(task["id"])
            if task.get("failed"):
                failed.append(task["id"])
                break
            completed.append(task)
        wait_time = sum(task["duration"] for task in tasks[: len(completed) + len(failed)])
        coordination_overhead = 0.0
    else:
        trace.extend(task["id"] for task in tasks)
        failed = [task["id"] for task in tasks if task.get("failed")]
        completed = [task for task in tasks if not task.get("failed")]
        wait_time = max(task["duration"] for task in tasks)
        coordination_overhead = 1.0

    trace.append("汇总")
    summary = _summarize(completed)
    return {
        "mode": mode,
        "trace": trace,
        "business_steps": len(trace),
        "failed_tasks": failed,
        "failure_count": len(failed),
        "wait_time": wait_time + SUMMARY_DURATION,
        "coordination_overhead": coordination_overhead,
        "summary": summary,
    }


def compare(failed_task=None):
    return {
        "sequential": run("sequential", failed_task),
        "parallel": run("parallel", failed_task),
    }


if __name__ == "__main__":
    for mode, result in compare().items():
        print(mode, result)
