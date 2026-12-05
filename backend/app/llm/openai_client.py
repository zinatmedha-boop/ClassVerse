
import os
from pathlib import Path

from dotenv import load_dotenv
from openai import OpenAI


class OpenAIClient:

    def __init__(self):

        # Load environment variables from backend/.env
        backend_dir = Path(__file__).resolve().parents[2]
        load_dotenv(backend_dir / ".env")

        api_key = os.getenv("OPENAI_API_KEY")
        self.model = os.getenv("OPENAI_MODEL", "gpt-5-mini")

        if not api_key:
            raise ValueError("OPENAI_API_KEY is missing.")

        self.client = OpenAI(api_key=api_key)

    def generate_response(
        self,
        agent: dict,
        topic: str,
        history: list,
        language_instructions: str,
    ) -> str:

        # Build the conversation history
        if history:
            previous_messages = "\n".join(
                f"{message['agent_name']}: {message['text']}"
                for message in history
            )
        else:
            previous_messages = "No one has spoken yet. Start the discussion."

        # Give the model its persona and conversation instructions
        instructions = f"""
You are {agent['name']}, a university student.

Your role: {agent['role']}

Your personality:
{agent['personality']}

Your conversation style:
{agent['conversation_style']}

{language_instructions}

IMPORTANT:
- Stay in character.
- Respond naturally to the previous messages.
- Contribute something relevant to the discussion.
- Do not repeat another student's response.
- Keep your response around 2-4 sentences.
- Write in natural Romanized Banglish.
"""

        prompt = f"""
Discussion topic: {topic}

Previous conversation:
{previous_messages}

Now write {agent['name']}'s next response.
"""

        # Send request to OpenAI
        response = self.client.responses.create(
            model=self.model,
            instructions=instructions,
            input=prompt,
            reasoning={"effort": "low"},
            text={"format": {"type": "text"}},
            max_output_tokens=500
        )

        # Display request information
        print("Response status:", response.status)

        if response.usage:
            print("Input tokens:", response.usage.input_tokens)
            print("Output tokens:", response.usage.output_tokens)

        # Check whether the model generated visible text
        if not response.output_text:
            print("No visible text was generated.")
            print("Incomplete details:", response.incomplete_details)
            raise RuntimeError("OpenAI returned an empty response.")

        return response.output_text.strip()

