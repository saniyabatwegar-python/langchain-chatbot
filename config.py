import os
from dataclasses import dataclass
from dotenv import load_dotenv

load_dotenv()


@dataclass(frozen=True)
class Settings:
    groq_api_key: str
    model_name: str = "llama-3.3-70b-versatile"
    temperature: float = 0.4
    max_history_messages: int = 10


def load_settings() -> Settings:
    api_key = os.getenv("GROQ_API_KEY", "").strip()
    if not api_key:
        raise ValueError(
            "Missing GROQ_API_KEY. Add your Groq API key to .env."
        )

    model_name = (
        os.getenv("MODEL_NAME", "llama-3.3-70b-versatile").strip()
        or "llama-3.3-70b-versatile"
    )

    try:
        temperature = float(os.getenv("TEMPERATURE", "0.4"))
    except ValueError as exc:
        raise ValueError("TEMPERATURE must be a valid float.") from exc

    try:
        max_history = int(os.getenv("MAX_HISTORY_MESSAGES", "10"))
    except ValueError as exc:
        raise ValueError("MAX_HISTORY_MESSAGES must be a valid integer.") from exc

    return Settings(
        groq_api_key=api_key,
        model_name=model_name,
        temperature=temperature,
        max_history_messages=max_history,
    )