
from collections import Counter

from backend.app.analysis.dataset_loader import load_sentiment_dataset


def inspect_dataset():
    """
    Inspect the Banglish sentiment dataset for:
    - Duplicate sentences
    - Conflicting sentiment labels
    - Unusual characters
    - Sentiment class distribution

    This function does not modify the original dataset.
    """

    df = load_sentiment_dataset()

    print("\n========== DATASET QUALITY REPORT ==========")

    # 1. Basic dataset information
    print("\n1. BASIC INFORMATION")
    print(f"Total sentences: {len(df)}")
    print(f"Total columns: {len(df.columns)}")

    # 2. Duplicate sentence inspection
    print("\n2. DUPLICATE SENTENCES")

    duplicate_mask = df.duplicated(subset=["text"], keep=False)
    duplicate_rows = df[duplicate_mask]

    print(f"Rows belonging to duplicate groups: {len(duplicate_rows)}")
    print(f"Unique duplicated sentences: {duplicate_rows['text'].nunique()}")

    # 3. Conflicting sentiment labels
    print("\n3. CONFLICTING SENTIMENT LABELS")

    label_counts = (
        duplicate_rows.groupby("text")["sentiment"].nunique()
    )

    conflicting_sentences = label_counts[label_counts > 1].index

    print(f"Sentences with conflicting labels: {len(conflicting_sentences)}")

    if len(conflicting_sentences) > 0:
        print("\nExamples of conflicting sentences:")

        conflicts = df[df["text"].isin(conflicting_sentences)]

        for sentence, group in conflicts.groupby("text"):
            print(f"\nSentence: {sentence}")
            print(f"Labels: {group['sentiment'].tolist()}")

    # 4. Sentiment distribution
    print("\n4. SENTIMENT DISTRIBUTION")

    distribution = df["sentiment"].value_counts()

    for sentiment, count in distribution.items():
        percentage = count / len(df) * 100
        print(f"{sentiment}: {count} ({percentage:.2f}%)")

    # 5. Unusual character inspection
    print("\n5. UNUSUAL CHARACTER INSPECTION")

    unusual_chars = Counter()

    for sentence in df["text"]:
        for char in sentence:
            # Allow English letters, numbers and whitespace.
            # Other characters are reported for manual inspection.
            if not (char.isascii() and (char.isalnum() or char.isspace())):
                unusual_chars[char] += 1

    if unusual_chars:
        print("Characters requiring inspection:")

        for char, count in unusual_chars.most_common(20):
            print(f"{repr(char)}: {count}")
    else:
        print("No unusual characters found.")
        print("\n6. SENTENCES CONTAINING UNUSUAL CHARACTERS")

    suspicious_chars = {"á", "ñ", "í"}

    for sentence in df["text"]:
        if any(char in sentence for char in suspicious_chars):
            print(f"Sentence: {sentence}")
    print("\n============================================")
    print("Dataset inspection completed.")


if __name__ == "__main__":
    inspect_dataset()
