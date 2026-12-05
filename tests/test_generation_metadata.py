import sys
from pathlib import Path

# Add the ClassVerse project root to Python's import path
sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from backend.app.agents.conversation import ConversationManager


# Fake generator representing MockLLMClient
class MockLLMClient:

    def generate_response(
        self, agent, topic, history, language_instructions
    ):
        return "Mock response for testing."


# Fake generator representing OpenAIClient
class OpenAIClient:

    def generate_response(
        self, agent, topic, history, language_instructions
    ):
        return "OpenAI response for testing."


def test_mock_generation_metadata():

    manager = ConversationManager(
        topic="Exam stress",
        rounds=1,
        response_generator=MockLLMClient()
    )

    conversation = manager.run()

    assert conversation["generation_source"] == "mock"


def test_openai_generation_metadata():

    manager = ConversationManager(
        topic="Exam stress",
        rounds=1,
        response_generator=OpenAIClient()
    )

    conversation = manager.run()

    assert conversation["generation_source"] == "openai"

