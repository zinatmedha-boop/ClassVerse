
from datetime import datetime, timezone
from uuid import uuid4

from backend.app.agents.personas import get_all_personas
from backend.app.agents.language import get_language_instructions


class ConversationManager:

    def __init__(
        self,
        topic: str,
        rounds: int = 2,
        response_generator=None
    ):
        # Validate the conversation topic
        if not topic or not topic.strip():
            raise ValueError("Conversation topic cannot be empty.")

        # Validate the number of rounds
        if rounds < 1:
            raise ValueError("Rounds must be at least 1.")

        # Basic conversation information
        self.conversation_id = str(uuid4())
        self.topic = topic.strip()
        self.rounds = rounds

        # Load the agents
        self.agents = get_all_personas()

        # Conversation history
        self.history = []

        # Language instructions
        self.language_instructions = get_language_instructions()

        # Store the selected response generator
        self.response_generator = response_generator

        # Dynamically identify the generation source
        if response_generator is None:
         self.generation_source = "unknown"

        elif response_generator.__class__.__name__ == "MockLLMClient":
         self.generation_source = "mock"

        elif response_generator.__class__.__name__ == "OpenAIClient":
         self.generation_source = "openai"

        else:
         self.generation_source = "unknown"

    def generate_agent_message(self, agent: dict) -> str:

        if self.response_generator is None:
            raise RuntimeError("No response generator configured.")

        response = self.response_generator.generate_response(
            agent=agent,
            topic=self.topic,
            history=self.history.copy(),
            language_instructions=self.language_instructions
        )

        if not isinstance(response, str) or not response.strip():
            raise ValueError(
                f"{agent['name']} generated an empty response."
            )

        return response.strip()

    def run(self) -> dict:

        if self.response_generator is None:
            raise RuntimeError("No response generator configured.")

        # Generate messages for every round
        for round_number in range(1, self.rounds + 1):

            for turn_number, agent in enumerate(
                self.agents, start=1
            ):

                response = self.generate_agent_message(agent)

                message = {
                    "message_id": len(self.history) + 1,
                    "agent_id": agent["agent_id"],
                    "agent_name": agent["name"],
                    "round": round_number,
                    "turn": turn_number,
                    "text": response
                }

                self.history.append(message)

        # Build the final conversation data
        conversation = {
            "conversation_id": self.conversation_id,
            "topic": self.topic,
            "language": "banglish",
            "script": "romanized",
            "rounds": self.rounds,

            "agents": [
                {
                    "agent_id": agent["agent_id"],
                    "name": agent["name"],
                    "role": agent["role"]
                }
                for agent in self.agents
            ],

            "messages": self.history,
            "message_count": len(self.history),
            "created_at": datetime.now(timezone.utc).isoformat(),
            "status": "completed",

            # Record which generator produced the conversation
            "generation_source": self.generation_source
        }

        return conversation
