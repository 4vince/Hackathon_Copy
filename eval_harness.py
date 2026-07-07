"""Runs batch tests to calculate accuracy vs token cost.

Loads tasks from the placeholder tasks file, runs each through the
router, and produces a report comparing expected vs actual routing
decisions alongside token cost summaries.
"""

import json

from config.settings import EVAL_REPORT_PATH, LOCAL_MODEL_NAME, REMOTE_MODEL_NAME
from main import route_task


def load_tasks(path: str = "tests/placeholder_tasks.json") -> list[dict]:
    with open(path, encoding="utf-8") as f:
        return json.load(f)


def run_eval(tasks: list[dict]) -> dict:
    results = []
    local_tokens = 0
    remote_tokens = 0
    local_count = 0
    remote_count = 0
    correct_routes = 0

    for task in tasks:
        res = route_task(task["prompt"], task_id=task["task_id"])
        actual_route = "local" if not res["escalated"] else "remote"
        expected_route = task.get("expected_route", "local")

        if actual_route == expected_route:
            correct_routes += 1

        if res["escalated"]:
            remote_tokens += res["tokens_used"]
            remote_count += 1
        else:
            local_tokens += res["tokens_used"]
            local_count += 1

        results.append({
            "task_id": task["task_id"],
            "expected_route": expected_route,
            "actual_route": actual_route,
            "confidence": res["confidence"],
        })

    total = len(tasks)
    accuracy = correct_routes / total * 100 if total else 0.0

    report = {
        "summary": {
            "total_tasks": total,
            "correct_routes": correct_routes,
            "accuracy_pct": round(accuracy, 2),
            "local_tokens": local_tokens,
            "remote_tokens": remote_tokens,
            "total_tokens": local_tokens + remote_tokens,
            "local_calls": local_count,
            "remote_calls": remote_count,
        },
        "results": results,
    }

    with open(EVAL_REPORT_PATH, "w", encoding="utf-8") as f:
        json.dump(report, f, indent=2)

    print(f"Accuracy: {accuracy:.1f}% ({correct_routes}/{total})")
    print(f"Tokens — local: {local_tokens}, remote: {remote_tokens}")
    print(f"Report written to {EVAL_REPORT_PATH}")
    return report


if __name__ == "__main__":
    tasks = load_tasks()
    run_eval(tasks)
