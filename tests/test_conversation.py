import unittest

from backend.app.agents.conversation import ConversationManager
from backend.app.llm.mock_client import MockLLMClient


class TestConversationManager(unittest.TestCase):

    def setUp(self):
        self.mock_client = MockLLMClient()

        self.manager = ConversationManager(
            topic="Exam stress",
            rounds=2,
            response_generator=self.mock_client
        )

        self.conversation = self.manager.run()

    def test_message_count(self):
        self.assertEqual(
            self.conversation["message_count"], 8
        )

    def test_agent_turn_order(self):
        expected_order = [
            "rafi", "mira", "sami", "nila",
            "rafi", "mira", "sami", "nila"
        ]

        actual_order = [
            message["agent_id"]
            for message in self.conversation["messages"]
        ]

        self.assertEqual(actual_order, expected_order)

    def test_language_configuration(self):
        self.assertEqual(
            self.conversation["language"], "banglish"
        )

        self.assertEqual(
            self.conversation["script"], "romanized"
        )

    def test_messages_are_not_empty(self):
        for message in self.conversation["messages"]:
            self.assertTrue(message["text"].strip())

    def test_message_ids_are_sequential(self):
        ids = [
            message["message_id"]
            for message in self.conversation["messages"]
        ]

        self.assertEqual(ids, list(range(1, 9)))


if __name__ == "__main__":
    unittest.main()
