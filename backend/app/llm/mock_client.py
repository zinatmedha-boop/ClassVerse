
class MockLLMClient:
    """
    Generates predefined Banglish responses for testing
    the ClassVerse conversation engine.

    These responses are NOT real LLM-generated research data.
    """

    MOCK_RESPONSES = {
        "rafi": [
            "Exam er age syllabus ta properly divide kora dorkar. Nahole last moment e onek pressure hoy.",
            "Amar mone hoy daily kichu time revise korle exam er stress onek kome jabe.",
        ],
        "mira": [
            "Exactly! But eto pressure nile abar mental health er upor effect pore. Majhe majhe break o dorkar.",
            "Amra chaile ekshathe study session korte pari. Tahole motivation tao thakbe.",
        ],
        "sami": [
            "Study plan banai, tarpor plan dekhei amar stress shuru hoye jay! 😂",
            "Break er kotha bolcho? Amar break usually study session er cheye longer hoy. 😂",
        ],
        "nila": [
            "What if amra small study groups banai? Everyone ekta topic explain korbe. It could make revision easier.",
            "Amra ekta shared checklist o maintain korte pari, so ke kon topic cover korlo seta track kora jabe.",
        ],
    }

    def __init__(self):
        self.response_counts = {
            agent_id: 0 for agent_id in self.MOCK_RESPONSES
        }

    def generate_response(
        self,
        agent: dict,
        topic: str,
        history: list,
        language_instructions: str,
    ) -> str:

        agent_id = agent["agent_id"]
        responses = self.MOCK_RESPONSES[agent_id]

        response_index = self.response_counts[agent_id]
        response = responses[
            response_index % len(responses)
        ]

        self.response_counts[agent_id] += 1

        return response
