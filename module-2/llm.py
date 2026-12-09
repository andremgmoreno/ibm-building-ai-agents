import os
from pathlib import Path

from dotenv import load_dotenv
from langchain_openai import ChatOpenAI


def create_llm() -> ChatOpenAI:
    module_directory = Path(__file__).resolve().parent
    load_dotenv(dotenv_path=module_directory.parent / ".env")
    load_dotenv(dotenv_path=module_directory / ".env")
    load_dotenv(dotenv_path=module_directory.parent / "module-1" / ".env")
    api_key = os.getenv("OPENAI_API_KEY")
    if not api_key:
        raise RuntimeError(
            "OPENAI_API_KEY is missing from the environment, project .env, "
            "module-2/.env, and module-1/.env."
        )
    return ChatOpenAI(model="gpt-6-luna", api_key=api_key)
