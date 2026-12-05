import uuid
from src.chatbot import ConversationalChatbot
from src.config import load_settings


def run_cli() -> None:
    try:
        settings = load_settings()
        bot = ConversationalChatbot(settings)
    except Exception as exc:
        print(f"Initialization error: {exc}")
        return

    session_id = f"session-{uuid.uuid4().hex[:8]}"
    print(f"Chatbot ready | Session ID: {session_id}")
    print("Commands: /new (new session), /clear (clear memory), /exit (quit)\n")

    while True:
        try:
            user_input = input("You: ").strip()
        except (KeyboardInterrupt, EOFError):
            print("\nExiting chat.")
            break

        if not user_input:
            continue

        command = user_input.lower()
        if command == "/exit":
            print("Exiting chat.")
            break
        if command == "/clear":
            bot.memory_manager.clear_session(session_id)
            print("[System] Memory cleared for current session.\n")
            continue
        if command == "/new":
            session_id = f"session-{uuid.uuid4().hex[:8]}"
            print(f"[System] Started new session: {session_id}\n")
            continue

        reply = bot.ask(user_input, session_id=session_id)
        print(f"Assistant: {reply}\n")


if __name__ == "__main__":
    run_cli()