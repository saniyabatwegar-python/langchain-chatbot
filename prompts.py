from langchain_core.prompts import ChatPromptTemplate, MessagesPlaceholder

SYSTEM_PROMPT = """You are a helpful, accurate, and clear AI assistant.
Behavior guidelines:
- Use prior turns from chat_history when answering follow-up questions.
- Ask a brief clarifying question if the user's request is ambiguous.
- State clearly when you do not know something rather than guessing.
- Keep responses concise and well-structured."""


def build_chat_prompt(system_prompt: str = SYSTEM_PROMPT) -> ChatPromptTemplate:
    return ChatPromptTemplate.from_messages(
        [
            ("system", system_prompt),
            MessagesPlaceholder(variable_name="chat_history"),
            ("human", "{input}"),
        ]
    )