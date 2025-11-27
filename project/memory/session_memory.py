class SessionMemory:
    def __init__(self) -> None:
        self.sessions: dict[str, dict] = {}

    def get_session(self, session_id: str) -> dict:
        if session_id not in self.sessions:
            self.sessions[session_id] = {
                "explanation_style": "short",
                "reading_speed": "normal",
                "history": [],
            }
        return self.sessions[session_id]

    def save_session(self, session_id: str, data: dict) -> None:
        self.sessions[session_id] = data
