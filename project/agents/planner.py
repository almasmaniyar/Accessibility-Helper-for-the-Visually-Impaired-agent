class Planner:
    """
    Planner agent: decides what kind of task to perform (describe, read text, identify objects)
    and what level of detail to use, based on user input and session memory.
    """

    def __init__(self):
        pass

    def plan(self, user_input: str, memory: dict, context: dict | None = None) -> dict:
        lower = user_input.lower()
        if "text" in lower or "read" in lower:
            task_type = "ocr"
        elif "object" in lower or "around me" in lower:
            task_type = "object_detection"
        elif "describe" in lower or "scene" in lower:
            task_type = "scene_description"
        else:
            task_type = "general_accessibility"

        detail = memory.get("explanation_style", "short")

        return {
            "task_type": task_type,
            "detail": detail,
            "tools": [],
        }
