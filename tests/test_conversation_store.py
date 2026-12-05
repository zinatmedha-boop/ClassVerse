
import json
import tempfile
import unittest
from pathlib import Path

from backend.app.database.conversation_store import ConversationStore


class TestConversationStore(unittest.TestCase):

    def setUp(self):
        self.temp_dir = tempfile.TemporaryDirectory()
        self.store = ConversationStore(
            storage_dir=self.temp_dir.name
        )

        self.conversation = {
            "conversation_id": "test-001",
            "topic": "Exam stress",
            "language": "banglish",
            "script": "romanized",
            "messages": [
                {
                    "message_id": 1,
                    "agent_id": "rafi",
                    "text": "Exam er preparation start kora dorkar."
                }
            ]
        }

    def tearDown(self):
        self.temp_dir.cleanup()

    def test_save_creates_json_file(self):
        path = self.store.save(self.conversation)

        self.assertTrue(path.exists())
        self.assertEqual(path.name, "test-001.json")

    def test_load_returns_saved_conversation(self):
        self.store.save(self.conversation)

        loaded = self.store.load("test-001")

        self.assertEqual(loaded, self.conversation)

    def test_json_preserves_text(self):
        path = self.store.save(self.conversation)

        with path.open("r", encoding="utf-8") as file:
            content = json.load(file)

        self.assertEqual(
            content["messages"][0]["text"],
            "Exam er preparation start kora dorkar."
        )

    def test_missing_conversation_raises_error(self):
        with self.assertRaises(FileNotFoundError):
            self.store.load("does-not-exist")


if __name__ == "__main__":
    unittest.main()
