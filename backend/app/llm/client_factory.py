
import os

from dotenv import load_dotenv
from pathlib import Path

from backend.app.llm.mock_client import MockLLMClient
from backend.app.llm.openai_client import OpenAIClient


# Load configuration
backend_dir = Path(__file__).resolve().parents[2]
load_dotenv(backend_dir / ".env")


def get_response_generator():

    mode = os.getenv("GENERATION_MODE", "mock").lower()

    if mode == "mock":
        print("Using MockLLMClient (free testing mode)")
        return MockLLMClient()

    elif mode == "openai":
        print("Using OpenAIClient")
        return OpenAIClient()

    else:
        raise ValueError(
            f"Unknown GENERATION_MODE: {mode}. "
            "Use 'mock' or 'openai'."
        )
