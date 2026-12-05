from langchain_core.chat_history import BaseChatMessageHistory, InMemoryChatMessageHistory
from langchain_core.messages import BaseMessage, trim_messages


class SessionMemoryManager:
    def __init__(self) -> None:
        self._sessions: dict[str, InMemoryChatMessageHistory] = {}

    def get_session_history(self, session_id: str) -> BaseChatMessageHistory:
        if not session_id or not session_id.strip():
            raise ValueError("session_id must be a non-empty string.")
        if session_id not in self._sessions:
            self._sessions[session_id] = InMemoryChatMessageHistory()
        return self._sessions[session_id]

    def clear_session(self, session_id: str) -> None:
        self._sessions.pop(session_id, None)


def trim_history(
    messages: list[BaseMessage], max_messages: int = 10
) -> list[BaseMessage]:
    if max_messages <= 0:
        return []
    return trim_messages(
        messages,
        max_tokens=max_messages,
        token_counter=len,
        strategy="last",
        start_on="human",
        include_system=False,
    )