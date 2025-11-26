def validate_task(task):
    errors = []
    if not task.get("title"):
        errors.append("Missing title")
    if not task.get("due_date"):
        errors.append("Missing due_date")
    if not isinstance(task.get("estimated_hours"), (int, float)):
        errors.append("Invalid estimated_hours")
    if not (1 <= task.get("importance", 0) <= 10):
        errors.append("Importance must be 1-10")
    return errors
