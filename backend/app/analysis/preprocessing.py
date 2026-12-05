
import re


BANGLISH_NORMALIZATION = {
    "valo": "bhalo",
    "bhaalo": "bhalo",
}


def normalize_banglish(text: str) -> str:
    words = text.split()

    normalized_words = [
        BANGLISH_NORMALIZATION.get(word, word)
        for word in words
    ]

    return " ".join(normalized_words)


def preprocess_text(text: str) -> str:
    """
    Clean and normalize Banglish text while preserving
    important sentiment-related words.
    """

    if not isinstance(text, str):
        return ""

    text = text.lower()
    text = re.sub(r"https?://\S+|www\.\S+", " ", text)
    text = text.replace('"', " ").replace("'", " ")
    text = re.sub(r"[^\w\s]", " ", text)
    text = text.replace("_", " ")
    text = re.sub(r"\s+", " ", text).strip()

    return normalize_banglish(text)
