class OcrTool:
    def run(self, image: str) -> str:
        return "Simulated OCR text."


class CaptionTool:
    def run(self, image: str, detail: str = "short") -> str:
        return f"Simulated {detail} caption."


class ObjectDetectionTool:
    def run(self, image: str) -> list:
        return ["object_1", "object_2"]


class SummarizerTool:
    def run(self, text: str) -> str:
        return f"Summary: {text[:60]}..."


class CalculatorTool:
    def run(self, expression: str) -> str:
        try:
            value = eval(expression, {"__builtins__": {}})
        except Exception:
            return "Error."
        return str(value)


class TtsTool:
    def run(self, text: str, speed: str = "normal") -> str:
        return f"Simulated audio ({speed})"
