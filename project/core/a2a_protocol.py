def create_message(sender: str, receiver: str, msg_type: str, payload: dict | None = None, session_id: str | None = None, trace_id: str | None = None) -> dict:
    return {
        "sender": sender,
        "receiver": receiver,
        "type": msg_type,
        "payload": payload or {},
        "session_id": session_id,
        "trace_id": trace_id,
    }
