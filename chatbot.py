from langchain_core.output_parsers import StrOutputParser
from langchain_core.runnables import RunnableLambda, RunnablePassthrough
from langchain_core.runnables.history import RunnableWithMessageHistory
from langchain_openai import ChatOpenAI

from src.config import Settings
from src.memory import SessionMemoryManager, trim_history
from src.prompts import build_chat_prompt


class ConversationalChatbot:
    def __init__(self, settings: Settings) -> None:
        self.settings = settings
        self.memory_manager = SessionMemoryManager()

        llm = ChatOpenAI(
            api_key=settings.groq_api_key,
            base_url="https://api.groq.com/openai/v1",
            model=settings.model_name,
            temperature=settings.temperature,
            timeout=30.0,
            max_retries=2,
        )

        prompt = build_chat_prompt()

        prepared_input = RunnablePassthrough.assign(
            chat_history=RunnableLambda(
                lambda x: trim_history(
                    x["chat_history"],
                    max_messages=self.settings.max_history_messages,
                )
            )
        )

        base_chain = prepared_input | prompt | llm | StrOutputParser()

        self.chain_with_history = RunnableWithMessageHistory(
            base_chain,
            self.memory_manager.get_session_history,
            input_messages_key="input",
            history_messages_key="chat_history",
        )

    def ask(self, user_message: str, session_id: str = "default") -> str:
        cleaned = user_message.strip()
        if not cleaned:
            return "Please enter a non-empty message."

        try:
            return self.chain_with_history.invoke(
                {"input": cleaned},
                config={"configurable": {"session_id": session_id}},
            )
        except ValueError as exc:
            return f"Invalid input: {exc}"
        except Exception as exc:
            return f"Unable to complete request right now: {exc}"