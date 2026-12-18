"""End-to-end regression across the three Module 6 schedules."""

from manager_workflow import run as manager_run
from sequential_parallel import compare as schedule_compare


def run_regression():
    """Run identical full-task fixtures through all three schedules."""
    normal = schedule_compare()
    normal["manager"] = manager_run()

    recoverable = schedule_compare(failed_task="客单价")
    recoverable["manager"] = manager_run(failure_plan=["客单价"])

    permanent = schedule_compare(failed_task="客单价")
    permanent["manager"] = manager_run(
        failure_plan=["客单价"], permanent_failure_plan=["客单价"]
    )
    return {"normal": normal, "recoverable_failure": recoverable, "permanent_failure": permanent}


def summarize(regression):
    summary = {}
    for scenario, results in regression.items():
        summary[scenario] = {}
        for mode, result in results.items():
            if mode == "manager":
                trace = result["trace"]
                status = result["status"]
                summary[scenario][mode] = {
                    "status": status,
                    "quality": result["summary"]["quality"],
                    "business_steps": len(trace),
                    "wait_time": result["wait_time"],
                    "failure_count": len(result["unresolved_failures"]),
                    "coordination_overhead": result["coordination_overhead"],
                }
            else:
                summary[scenario][mode] = {
                    "status": "completed" if not result["failed_tasks"] else "partial",
                    "quality": result["summary"]["quality"],
                    "business_steps": result["business_steps"],
                    "wait_time": result["wait_time"],
                    "failure_count": result["failure_count"],
                    "coordination_overhead": result["coordination_overhead"],
                }
    return summary


if __name__ == "__main__":
    for scenario, results in summarize(run_regression()).items():
        print(scenario)
        for mode, result in results.items():
            print(f"  {mode}: {result}")
