import uuid
from datetime import datetime

class Logger:
    def _log(self, level: str, msg: str, **kwargs) -> None:
        timestamp = datetime.utcnow().isoformat()
        extras = " ".join(f"{k}={v!r}" for k, v in kwargs.items())
        print(f"[{timestamp}] [{level}] {msg} {extras}")

    def info(self, msg: str, **kwargs) -> None:
        self._log("INFO", msg, **kwargs)


logger = Logger()

def create_trace_id() -> str:
    return str(uuid.uuid4())
