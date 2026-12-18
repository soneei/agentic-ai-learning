"""Deterministic Manager workflow for Module 6.

The Manager dispatches independent tasks, checks result quality, retries only
failed or insufficient tasks, and stops after a bounded retry count.
"""

from copy import deepcopy

from sequential_parallel import SUMMARY_DURATION, TASKS, fixed_tasks

MAX_RETRIES = 1
MIN_VALID_RESULTS = 2


def run(failure_plan=None, quality_plan=None, permanent_failure_plan=None):
    failure_plan = list(failure_plan or [])
    quality_plan = list(quality_plan or [])
    permanent_failure_plan = set(permanent_failure_plan or [])
    tasks = fixed_tasks()
    trace = ["manager:inspect_request", "manager:dispatch_independent_tasks"]
    decision_count = 1
    retry_count = 0
    completed = []
    failed = []
    unresolved = []
    task_attempts = {}

    for task in tasks:
        task_attempts[task["id"]] = 1
        if task["id"] in failure_plan:
            failed.append(task["id"])
            trace.append(f"manager:task_failed:{task['id']}:attempt1")
        else:
            completed.append(deepcopy(task))
            trace.append(f"manager:task_completed:{task['id']}:attempt1")

    decision_count += 1
    trace.append("manager:check_results")
    needs_retry = list(dict.fromkeys(failed))
    for task in completed:
        if task["id"] in quality_plan:
            task["results"] = task["results"][:1]
            task["valid"] = 1
            if task["id"] not in needs_retry:
                needs_retry.append(task["id"])
            trace.append(f"manager:quality_insufficient:{task['id']}")

    for task_id in needs_retry:
        retry_count += 1
        task_attempts[task_id] = 2
        trace.append(f"manager:retry:{task_id}:attempt2")
        if task_id in permanent_failure_plan:
            unresolved.append(task_id)
            trace.append(f"manager:retry_failed:{task_id}")
        else:
            replacement = next(task for task in tasks if task["id"] == task_id)
            completed = [task for task in completed if task["id"] != task_id]
            completed.append(deepcopy(replacement))
            failed = [item for item in failed if item != task_id]
            trace.append(f"manager:retry_succeeded:{task_id}")

    decision_count += 1
    if unresolved:
        trace.append("manager:stop_unresolved_failure")
        status = "partial"
    else:
        trace.append("manager:dispatch_summary")
        trace.append("manager:summary_completed")
        status = "completed"

    results = [item for task in completed for item in task["results"]]
    valid = sum(task["valid"] for task in completed)
    return {
        "status": status,
        "trace": trace,
        "completed_tasks": [task["id"] for task in completed],
        "failed_tasks": failed,
        "unresolved_failures": unresolved,
        "summary": {"valid_results": valid, "total_results": len(results), "quality": valid / len(results) if results else 0.0},
        "decision_count": decision_count,
        "retry_count": retry_count,
        "coordination_overhead": decision_count + retry_count,
        "wait_time": max(task["duration"] for task in TASKS) + (SUMMARY_DURATION if not unresolved else 0.0),
        "task_attempts": task_attempts,
    }


if __name__ == "__main__":
    print(run())
