
import re

from backend.app.analysis.topics import TOPIC_KEYWORDS


GENERIC_KEYWORDS = {
    "study", "studying", "exam", "exams",
    "subject", "student", "teacher",
    "motivation", "progress", "focus"
}


def analyze_relevance(conversation: dict) -> dict:
    """Analyze message relevance using topic-specific keywords."""

    original_topic = conversation.get("topic", "").strip()

    topic_lookup = {
        name.lower(): name
        for name in TOPIC_KEYWORDS
    }

    topic = topic_lookup.get(original_topic.lower())

    if topic is None:
        raise ValueError(
            f"Unsupported topic: {original_topic}. "
            f"Available topics: {', '.join(TOPIC_KEYWORDS)}"
        )

    messages = conversation.get("messages", [])

    if not messages:
        raise ValueError("Conversation has no messages.")

    keywords = TOPIC_KEYWORDS[topic]
    results = []

    for message in messages:
        text = message.get("text", "").lower()
        matched_keywords = []

        for keyword in keywords:
            pattern = (
                r"(?<!\w)"
                + re.escape(keyword.lower())
                + r"(?!\w)"
            )

            if re.search(pattern, text):
                matched_keywords.append(keyword)

        # Separate distinctive terms from generic terms.
        strong_matches = [
            keyword for keyword in matched_keywords
            if keyword not in GENERIC_KEYWORDS
        ]

        # Simple evidence score, not a probability.
        score = min(len(matched_keywords) / 5, 1.0)

        # Classification based on keyword evidence.
        is_relevant = (
            len(strong_matches) >= 1
            or len(matched_keywords) >= 3
        )

        results.append({
            "message_id": message.get("message_id"),
            "agent_id": message.get("agent_id"),
            "agent_name": message.get("agent_name"),
            "text": message.get("text"),
            "relevance_score": round(score, 4),
            "relevance_label": (
                "relevant" if is_relevant else "less_relevant"
            ),
            "matched_keywords": matched_keywords,
            "strong_matches": strong_matches
        })

    average_score = sum(
        result["relevance_score"]
        for result in results
    ) / len(results)

    relevant_count = sum(
        result["relevance_label"] == "relevant"
        for result in results
    )

    return {
        "topic": topic,
        "average_relevance": round(average_score, 4),
        "message_count": len(results),
        "relevant_message_count": relevant_count,
        "less_relevant_message_count": (
            len(results) - relevant_count
        ),
        "results": results
    }
