class Evaluator:
    """
    Evaluator agent: simplifies, adapts and finalizes the worker result.
    """

    def __init__(self):
        pass

    def evaluate(self, worker_result: dict, context: dict | None, memory: dict) -> str:
        base_text = worker_result.get("combined_output", "")
        style = memory.get("explanation_style", "short")
        speed = memory.get("reading_speed", "normal")

        return (
            f"[Style: {style}, Reading speed: {speed}] "
            f"{base_text} "
            "This is a simplified accessibility-friendly description."
        )
