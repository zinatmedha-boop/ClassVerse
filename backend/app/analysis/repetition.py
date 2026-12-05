
"""
Repetition analysis for ClassVerse.

Detects exact and near-duplicate messages within a conversation.
Identifies whether repetition comes from the same agent or another agent.
"""

import re

from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity


SIMILARITY_THRESHOLD = 0.75


def normalize_text(text: str) -> str:
    """Normalize text for exact repetition comparison."""

    if not isinstance(text, str):
        return ""

    text = text.lower()
    text = re.sub(r"[^\w\s]", " ", text)
    text = re.sub(r"\s+", " ", text).strip()

    return text


def analyze_repetition(conversation: dict) -> dict:
    """
    Compare every message with previous messages.

    Repetition types:
    - exact: identical after normalization
    - near: high lexical similarity

    Repetition source:
    - self_repetition: same agent
    - cross_agent_repetition: different agent
    """

    messages = conversation.get("messages", [])

    if not messages:
        raise ValueError("Conversation has no messages.")

    results = []
    previous_messages = []

    for message in messages:
        current_text = message.get("text", "")
        normalized_current = normalize_text(current_text)

        detected_repetitions = []

        if normalized_current and previous_messages:

            # First check for exact repetition.
            exact_matches = [
                previous
                for previous in previous_messages
                if previous["normalized_text"] == normalized_current
            ]

            if exact_matches:
                for previous in exact_matches:
                    repetition_source = (
                        "self_repetition"
                        if previous["agent_id"] == message.get("agent_id")
                        else "cross_agent_repetition"
                    )

                    detected_repetitions.append({
                        "repeated_message_id": previous["message_id"],
                        "repeated_agent_id": previous["agent_id"],
                        "repeated_agent_name": previous["agent_name"],
                        "repetition_type": "exact",
                        "repetition_source": repetition_source,
                        "similarity_score": 1.0
                    })

            else:
                # Compare against previous messages using word and
                # character-level TF-IDF features.
                comparison_texts = [
                    previous["normalized_text"]
                    for previous in previous_messages
                ]

                comparison_texts.append(normalized_current)

                vectorizer = TfidfVectorizer(
                    analyzer="char",
                    ngram_range=(2, 5),
                    min_df=1
                )

                try:
                    matrix = vectorizer.fit_transform(comparison_texts)

                    similarities = cosine_similarity(
                        matrix[-1],
                        matrix[:-1]
                    ).flatten()

                    for index, similarity in enumerate(similarities):
                        score = float(similarity)

                        if score >= SIMILARITY_THRESHOLD:
                            previous = previous_messages[index]

                            repetition_source = (
                                "self_repetition"
                                if previous["agent_id"] == message.get("agent_id")
                                else "cross_agent_repetition"
                            )

                            detected_repetitions.append({
                                "repeated_message_id": previous["message_id"],
                                "repeated_agent_id": previous["agent_id"],
                                "repeated_agent_name": previous["agent_name"],
                                "repetition_type": "near",
                                "repetition_source": repetition_source,
                                "similarity_score": round(score, 4)
                            })

                except ValueError:
                    # Happens when the text contains no usable
                    # character n-grams.
                    pass

        results.append({
            "message_id": message.get("message_id"),
            "agent_id": message.get("agent_id"),
            "agent_name": message.get("agent_name"),
            "text": current_text,
            "has_repetition": len(detected_repetitions) > 0,
            "repetition_count": len(detected_repetitions),
            "repetitions": detected_repetitions
        })

        # Store this message so future messages can be compared to it.
        previous_messages.append({
            "message_id": message.get("message_id"),
            "agent_id": message.get("agent_id"),
            "agent_name": message.get("agent_name"),
            "normalized_text": normalized_current
        })

    repeated_message_count = sum(
        result["has_repetition"]
        for result in results
    )

    return {
        "message_count": len(messages),
        "repeated_message_count": repeated_message_count,
        "non_repeated_message_count": (
            len(messages) - repeated_message_count
        ),
        "similarity_threshold": SIMILARITY_THRESHOLD,
        "results": results
    }
