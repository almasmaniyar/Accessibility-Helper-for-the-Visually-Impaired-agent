def build_planner_context(user_input: str, memory: dict) -> dict:
    return {
        "system": "Planner agent context",
        "user_input": user_input,
        "preferences": memory,
    }


def build_worker_context(plan: dict) -> dict:
    return {
        "system": "Worker agent context",
        "plan": plan,
    }


def build_evaluator_context(worker_result: dict, memory: dict) -> dict:
    return {
        "system": "Evaluator agent context",
        "worker_result": worker_result,
        "preferences": memory,
    }
