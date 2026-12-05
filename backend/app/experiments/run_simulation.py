
from backend.app.agents.conversation import ConversationManager
from backend.app.llm.client_factory import get_response_generator
from backend.app.database.conversation_store import ConversationStore


def run_simulation(topic: str, rounds: int = 2):

    # 1. Get the configured response generator
    response_generator = get_response_generator()

    # 2. Initialize the conversation manager
    manager = ConversationManager(
        topic=topic,
        rounds=rounds,
        response_generator=response_generator
    )

    # 3. Generate the conversation
    conversation = manager.run()

    # 4. Initialize storage
    store = ConversationStore()

    # 5. Save the conversation
    saved_path = store.save(conversation)

    print("\nClassVerse simulation completed!")
    print(f"Topic: {topic}")
    print(f"Messages generated: {conversation['message_count']}")
    print(f"Saved to: {saved_path}")

    return conversation


if __name__ == "__main__":

    run_simulation(
        topic="Exam stress",
        rounds=2
    )
