
from pathlib import Path
import pandas as pd

from backend.app.analysis.preprocessing import preprocess_text


# Locate the ClassVerse project directory
PROJECT_ROOT = Path(__file__).resolve().parents[3]

# Dataset location
DATASET_DIR = (
    PROJECT_ROOT
    / "data"
    / "lexicons"
    / "banglish_sentiment"
)


def load_sentiment_dataset():
    """
    Load, label, and preprocess the Banglish sentiment dataset.

    Returns:
        pandas.DataFrame: A dataset containing text and sentiment columns.
    """

    files = {
        "positive": "banglish.pos",
        "negative": "banglish.neg",
        "neutral": "banglish.neu",
    }

    records = []

    for sentiment, filename in files.items():
        file_path = DATASET_DIR / filename

        if not file_path.exists():
            raise FileNotFoundError(
                f"Dataset file not found: {file_path}"
            )

        # Dataset files use Windows-1252 encoding
        with open(file_path, "r", encoding="cp1252") as file:
            for line in file:
                original_text = line.strip()

                if not original_text:
                    continue

                cleaned_text = preprocess_text(original_text)

                if not cleaned_text:
                    continue

                records.append({
                    "text": cleaned_text,
                    "sentiment": sentiment,
                })

    df = pd.DataFrame(records, columns=["text", "sentiment"])

    # Count duplicates without removing them
    duplicate_count = df.duplicated(subset=["text"]).sum()

    print("\n========== DATASET SUMMARY ==========")
    print(f"Total sentences loaded: {len(df)}")
    print(f"Duplicate sentences found: {duplicate_count}")

    print("\nSentiment distribution:")
    print(df["sentiment"].value_counts())

    print("\nSample sentences:")
    print(df.head())

    print("=====================================\n")

    return df
