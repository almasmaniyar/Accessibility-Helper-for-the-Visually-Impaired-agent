from project.agents.planner import Planner
from project.agents.worker import Worker
from project.agents.evaluator import Evaluator
from project.memory.session_memory import SessionMemory
from project.core.context_engineering import build_planner_context, build_worker_context, build_evaluator_context

class MainAgent:
    def __init__(self) -> None:
        self.planner = Planner()
        self.worker = Worker()
        self.evaluator = Evaluator()
        self.memory = SessionMemory()

    def handle_message(self, user_input: str, image_path: str | None = None, session_id: str | None = None) -> dict:
        if session_id is None:
            session_id = "demo-session"

        session_memory = self.memory.get_session(session_id)

        planner_context = build_planner_context(user_input, session_memory)
        plan = self.planner.plan(user_input, session_memory, planner_context)

        worker_context = build_worker_context(plan)
        worker_result = self.worker.work(plan, user_input, worker_context, image_path=image_path)

        evaluator_context = build_evaluator_context(worker_result, session_memory)
        final_text = worker_result.get("combined_output")

        session_memory["history"].append({"input": user_input, "response": final_text})
        self.memory.save_session(session_id, session_memory)

        return {"response": final_text}

def run_agent(user_input: str, image_path: str | None = None):
    agent = MainAgent()
    result = agent.handle_message(user_input, image_path=image_path)
    return result["response"]
