"""Validate and order a declarative workflow without executing any task."""
import argparse
import json
from pathlib import Path

def order_tasks(document):
    if not isinstance(document, dict) or not isinstance(document.get("tasks"), list):
        raise ValueError("Expected an object with a tasks array")
    tasks = {}
    for task in document["tasks"]:
        if not isinstance(task, dict):
            raise ValueError("Each task must be an object")
        name = task.get("id")
        deps = task.get("depends_on", [])
        if not isinstance(name, str) or not name.strip() or name in tasks:
            raise ValueError("Task IDs must be unique nonempty strings")
        if not isinstance(deps, list) or any(not isinstance(d, str) for d in deps):
            raise ValueError(f"Invalid dependencies: {name}")
        tasks[name] = set(deps)
    for name, deps in tasks.items():
        if deps - tasks.keys():
            raise ValueError(f"Unknown dependencies for {name}")
    ordered = []
    remaining = dict(tasks)
    while remaining:
        ready = [name for name, deps in remaining.items() if deps <= set(ordered)]
        if not ready:
            raise ValueError("Dependency cycle detected")
        for name in ready:
            ordered.append(name)
            del remaining[name]
    return ordered

def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("workflow", type=Path)
    args = parser.parse_args(argv)
    try:
        document = json.loads(args.workflow.read_text(encoding="utf-8"))
        print(json.dumps({"execution_order": order_tasks(document)}, indent=2))
    except (ValueError, OSError) as exc:
        parser.exit(1, f"Error: {exc}\n")

if __name__ == "__main__":
    main()
