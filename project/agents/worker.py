from ultralytics import YOLO
import os

class Worker:
    """
    Worker agent: Executes the plan. Now supports real YOLO object detection.
    """

    def __init__(self):
        self.model = YOLO("yolov8n.pt")

    def work(self, plan: dict, user_input: str, context: dict | None = None, image_path: str | None = None) -> dict:
        task_type = plan.get("task_type", "general_accessibility")
        detail = plan.get("detail", "short")

        if task_type == "object_detection" and image_path and os.path.exists(image_path):
            results = self.model(image_path)
            names = results[0].names
            classes = results[0].boxes.cls.tolist()
            detected_objects = list({names[int(cls)] for cls in classes})
            combined_output = f"Detected objects: {', '.join(detected_objects)}" if detected_objects else "No objects detected."
        else:
            combined_output = (
                f"Simulated {task_type} task for input: '{user_input}'. "
                f"Planned detail level: '{detail}'."
            )

        return {
            "task_type": task_type,
            "detail": detail,
            "combined_output": combined_output,
            "tools_used": plan.get("tools", []),
        }
