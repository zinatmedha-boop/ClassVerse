
import unittest

from backend.app.agents.personas import (
    PERSONAS,
    TURN_ORDER,
    get_persona,
    get_all_personas,
)

from backend.app.agents.language import (
    LANGUAGE_CONFIG,
    get_language_instructions,
)


class TestClassVerseAgents(unittest.TestCase):

    def test_four_personas_exist(self):
        self.assertEqual(len(PERSONAS), 4)

    def test_turn_order(self):
        self.assertEqual(
            TURN_ORDER,
            ["rafi", "mira", "sami", "nila"]
        )

    def test_get_persona(self):
        rafi = get_persona("rafi")

        self.assertEqual(rafi["name"], "Rafi")
        self.assertEqual(rafi["role"], "Studious student")

    def test_invalid_persona(self):
        with self.assertRaises(ValueError):
            get_persona("unknown")

    def test_all_personas_follow_turn_order(self):
        agents = get_all_personas()

        self.assertEqual(
            [agent["agent_id"] for agent in agents],
            TURN_ORDER
        )

    def test_banglish_configuration(self):
        self.assertEqual(
            LANGUAGE_CONFIG["language"],
            "banglish"
        )

        self.assertEqual(
            LANGUAGE_CONFIG["script"],
            "romanized"
        )

    def test_language_instructions_exist(self):
        instructions = get_language_instructions()

        self.assertIn("Romanized Bangla", instructions)
        self.assertIn("English", instructions)


if __name__ == "__main__":
    unittest.main()
