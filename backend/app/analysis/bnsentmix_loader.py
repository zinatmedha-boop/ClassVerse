
from pathlib import Path

import pandas as pd

from backend.app.analysis.preprocessing import preprocess_text


PROJECT_ROOT = Path(__file__).resolve().parents[3]

DEFAULT_DATASET_PATH = (
    PROJECT_ROOT / "data" / "datasets" / "bnsentmix" / "dataset.csv"
)

LABEL_MAP = {
    0: "positive",
    1: "negative",
    2: "neutral",
    3: "mixed",
}


def load_bnsentmix_dataset(path=DEFAULT_DATASET_PATH):
    """Load and clean the BnSentMix sentiment dataset."""

    df = pd.read_csv(path)

    required_columns = {"Sentence", "Label"}
    if not required_columns.issubset(df.columns):
        raise ValueError(
            f"Dataset must contain columns: {required_columns}"
        )

    if df["Sentence"].isna().any() or df["Label"].isna().any():
        raise ValueError("Dataset contains missing values.")

    invalid_labels = set(df["Label"].unique()) - set(LABEL_MAP)
    if invalid_labels:
        raise ValueError(f"Invalid sentiment labels: {invalid_labels}")

    # Identify sentences that have more than one sentiment label.
    label_counts = df.groupby("Sentence")["Label"].nunique()
    conflicting_sentences = label_counts[label_counts > 1].index

    # Exclude every row belonging to a conflicting sentence.
    df = df[~df["Sentence"].isin(conflicting_sentences)].copy()

    # Convert numeric labels into sentiment names.
    df["sentiment"] = df["Label"].map(LABEL_MAP)

    # Apply the project's existing preprocessing.
    df["text"] = df["Sentence"].apply(preprocess_text)

    # Remove rows that become empty after preprocessing.
    df = df[df["text"].str.strip() != ""].copy()

    return df[["text", "sentiment"]].reset_index(drop=True)
