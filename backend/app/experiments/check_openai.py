
from backend.app.llm.openai_client import OpenAIClient
from backend.app.agents.personas import get_persona
from backend.app.agents.language import get_language_instructions


def main():

    print("Connecting to OpenAI...")

    client = OpenAIClient()

    rafi = get_persona("rafi")

    print(f"Testing model: {client.model}")
    print("Generating Rafi's response...\n")

    response = client.generate_response(
        agent=rafi,
        topic="Exam stress",
        history=[],
        language_instructions=get_language_instructions()
    )

    print("Rafi's response:")
    print(response)


if __name__ == "__main__":
    main()
