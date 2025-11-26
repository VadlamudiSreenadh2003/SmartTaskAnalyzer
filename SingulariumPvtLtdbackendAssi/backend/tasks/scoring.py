from datetime import date

def detect_cycles(tasks):
    graph = {t["title"]: t.get("dependencies", []) for t in tasks}
    visited, stack, cycle_nodes = set(), set(), set()

    def dfs(node):
        if node in stack:
            cycle_nodes.add(node)
            return
        if node in visited:
            return
        visited.add(node)
        stack.add(node)
        for dep in graph.get(node, []):
            if dep in graph:
                dfs(dep)
        stack.remove(node)

    for node in graph:
        dfs(node)

    return cycle_nodes


def score_tasks(tasks, strategy="smart_balance"):
    today = date.today()
    cycles = detect_cycles(tasks)

    for task in tasks:
        due = date.fromisoformat(task["due_date"])
        days_left = (due - today).days

        urgency = 2 if days_left < 0 else 1 / (days_left + 1)
        importance = task["importance"] / 10
        effort = 1 / (task["estimated_hours"] + 1)
        dependency_weight = 1 + len(task.get("dependencies", [])) * 0.3

        if strategy == "fastest_wins":
            score = effort * 2
        elif strategy == "high_impact":
            score = importance * 2
        elif strategy == "deadline_driven":
            score = urgency * 2
        else:
            score = urgency + importance + effort + dependency_weight

        if task["title"] in cycles:
            score *= 0.5

        task["score"] = round(score, 3)
        task["explanation"] = f"Urgency:{urgency}, Importance:{importance}, Effort:{effort}"
    return sorted(tasks, key=lambda x: x["score"], reverse=True)
