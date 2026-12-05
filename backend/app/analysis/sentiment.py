
from pathlib import Path

import joblib
import pandas as pd

from sklearn.feature_extraction import DictVectorizer
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.linear_model import LogisticRegression
from sklearn.pipeline import FeatureUnion, Pipeline
from sklearn.preprocessing import FunctionTransformer
from sklearn.model_selection import StratifiedGroupKFold
from sklearn.metrics import (
    accuracy_score,
    classification_report,
    confusion_matrix,
    f1_score,
)


from backend.app.analysis.bnsentmix_loader import load_bnsentmix_dataset


LABELS = ["positive", "negative", "neutral", "mixed"]

MODEL_DIR = Path(__file__).resolve().parents[2] / "models"
MODEL_PATH = MODEL_DIR / "sentiment_model.joblib"

FINAL_CONFIG = {
    "word_ngram_range": (1, 2),
    "char_ngram_range": (2, 6),
    "c": 2.0,
}


# Experimental linguistic feature vocabularies.
NEGATION_WORDS = {
    "na", "nai", "noy", "nei", "nah", "naki", "never", "not",
}

CONTRAST_WORDS = {
    "kintu", "but", "tobe", "though", "however", "although",
}

INTENSIFIER_WORDS = {
    "khub", "onek", "onek beshi", "onek onek",
    "very", "really", "extremely",
}


def extract_sentence_features(texts):
    """
    Extract simple sentence-level linguistic features.

    These features are experimental. They do not determine
    sentiment directly; the classifier learns their importance.
    """
    features = []

    for text in texts:
        if not isinstance(text, str):
            text = ""

        words = text.lower().split()
        word_set = set(words)
        word_count = len(words)

        features.append({
            "word_count": word_count,
            "character_count": len(text),
            "average_word_length": (
                sum(len(word) for word in words) / word_count
                if word_count else 0
            ),
            "has_negation": int(bool(word_set & NEGATION_WORDS)),
            "negation_count": sum(
                word in NEGATION_WORDS for word in words
            ),
            "has_contrast": int(bool(word_set & CONTRAST_WORDS)),
            "contrast_count": sum(
                word in CONTRAST_WORDS for word in words
            ),
            "has_intensifier": int(
                any(
                    phrase in text
                    for phrase in INTENSIFIER_WORDS
                )
            ),
            "has_question_word": int(
                bool(word_set & {
                    "ki", "kno", "kobe", "koto",
                    "kon", "keno", "kmne", "kivabe",
                })
            ),
            "has_request_word": int(
                bool(word_set & {
                    "den", "denna", "dekhan",
                    "bolen", "suggest", "chai",
                })
            ),
            "has_first_person": int(
                bool(word_set & {
                    "ami", "amar", "amr", "we", "i", "my",
                })
            ),
        })

    return features


def create_text_features(
    word_ngram_range=(1, 2),
    char_ngram_range=(2, 5),
):
    """Create the existing word and character TF-IDF features."""
    word_vectorizer = TfidfVectorizer(
        analyzer="word",
        ngram_range=word_ngram_range,
        min_df=2,
        sublinear_tf=True,
    )

    char_vectorizer = TfidfVectorizer(
        analyzer="char",
        ngram_range=char_ngram_range,
        min_df=2,
        sublinear_tf=True,
    )

    return FeatureUnion([
        ("word", word_vectorizer),
        ("char", char_vectorizer),
    ])


def create_sentiment_model(
    word_ngram_range=(1, 2),
    char_ngram_range=(2, 5),
    c=1.0,
):
    """Create the original TF-IDF baseline model."""
    features = create_text_features(
        word_ngram_range,
        char_ngram_range,
    )

    classifier = LogisticRegression(
        C=c,
        max_iter=1000,
        class_weight="balanced",
        random_state=42,
    )

    return Pipeline([
        ("features", features),
        ("classifier", classifier),
    ])


def create_sentiment_model_with_features(
    word_ngram_range=(1, 2),
    char_ngram_range=(2, 5),
    c=1.0,
):
    """
    Create an experimental model combining TF-IDF
    with sentence-level linguistic features.
    """
    text_features = create_text_features(
        word_ngram_range,
        char_ngram_range,
    )

    linguistic_features = Pipeline([
        (
            "extract",
            FunctionTransformer(
                extract_sentence_features,
                validate=False,
            ),
        ),
        ("vectorize", DictVectorizer()),
    ])

    combined_features = FeatureUnion([
        ("text", text_features),
        ("linguistic", linguistic_features),
    ])

    classifier = LogisticRegression(
        C=c,
        max_iter=1000,
        class_weight="balanced",
        random_state=42,
    )

    return Pipeline([
        ("features", combined_features),
        ("classifier", classifier),
    ])


def prepare_dataset():
    """Split data while keeping identical sentences together."""
    df = load_bnsentmix_dataset()

    outer_split = StratifiedGroupKFold(
        n_splits=5,
        shuffle=True,
        random_state=42,
    )

    train_val_idx, test_idx = next(
        outer_split.split(
            df["text"],
            df["sentiment"],
            groups=df["text"],
        )
    )

    train_val = df.iloc[train_val_idx].copy()
    test_data = df.iloc[test_idx].copy()

    inner_split = StratifiedGroupKFold(
        n_splits=4,
        shuffle=True,
        random_state=42,
    )

    train_idx, val_idx = next(
        inner_split.split(
            train_val["text"],
            train_val["sentiment"],
            groups=train_val["text"],
        )
    )

    train_data = train_val.iloc[train_idx].copy()
    val_data = train_val.iloc[val_idx].copy()

    return train_data, val_data, test_data


def train_sentiment_model(
    train_data,
    word_ngram_range=(1, 2),
    char_ngram_range=(2, 5),
    c=1.0,
):
    """Train the original baseline model."""
    model = create_sentiment_model(
        word_ngram_range=word_ngram_range,
        char_ngram_range=char_ngram_range,
        c=c,
    )

    model.fit(train_data["text"], train_data["sentiment"])

    return model


def train_sentiment_model_with_features(
    train_data,
    word_ngram_range=(1, 2),
    char_ngram_range=(2, 5),
    c=1.0,
):
    """Train the experimental linguistic-feature model."""
    model = create_sentiment_model_with_features(
        word_ngram_range=word_ngram_range,
        char_ngram_range=char_ngram_range,
        c=c,
    )

    model.fit(train_data["text"], train_data["sentiment"])

    return model


def evaluate_sentiment_model(model, test_data):
    """Evaluate a trained classifier."""
    predictions = model.predict(test_data["text"])

    return {
        "accuracy": accuracy_score(
            test_data["sentiment"], predictions
        ),
        "macro_f1": f1_score(
            test_data["sentiment"],
            predictions,
            average="macro",
        ),
        "classification_report": classification_report(
            test_data["sentiment"],
            predictions,
            labels=LABELS,
            zero_division=0,
        ),
        "confusion_matrix": confusion_matrix(
            test_data["sentiment"],
            predictions,
            labels=LABELS,
        ),
    }


def compare_baseline_and_feature_model(train_data, val_data):
    """
    Compare the original baseline against the experimental
    model using the same training and validation data.
    """
    baseline = train_sentiment_model(
        train_data,
        word_ngram_range=(1, 2),
        char_ngram_range=(2, 5),
        c=1.0,
    )

    experimental = train_sentiment_model_with_features(
        train_data,
        word_ngram_range=(1, 2),
        char_ngram_range=(2, 5),
        c=1.0,
    )

    results = {}

    for name, model in [
        ("baseline", baseline),
        ("experimental", experimental),
    ]:
        predictions = model.predict(val_data["text"])

        report = classification_report(
            val_data["sentiment"],
            predictions,
            labels=LABELS,
            output_dict=True,
            zero_division=0,
        )

        results[name] = {
            "accuracy": accuracy_score(
                val_data["sentiment"], predictions
            ),
            "macro_f1": f1_score(
                val_data["sentiment"],
                predictions,
                average="macro",
            ),
            "positive_f1": report["positive"]["f1-score"],
            "negative_f1": report["negative"]["f1-score"],
            "neutral_f1": report["neutral"]["f1-score"],
            "mixed_f1": report["mixed"]["f1-score"],
        }

    return results


def compare_hyperparameters(train_data, val_data):
    """Compare 12 combined TF-IDF configurations."""
    word_ranges = [(1, 2), (1, 3)]
    char_ranges = [(2, 5), (2, 6)]
    c_values = [0.5, 1.0, 2.0]

    results = {}

    for word_range in word_ranges:
        for char_range in char_ranges:
            for c in c_values:
                model = train_sentiment_model(
                    train_data,
                    word_ngram_range=word_range,
                    char_ngram_range=char_range,
                    c=c,
                )

                predictions = model.predict(val_data["text"])

                report = classification_report(
                    val_data["sentiment"],
                    predictions,
                    labels=LABELS,
                    output_dict=True,
                    zero_division=0,
                )

                configuration = {
                    "word_ngrams": word_range,
                    "char_ngrams": char_range,
                    "C": c,
                }

                results[str(configuration)] = {
                    "accuracy": accuracy_score(
                        val_data["sentiment"], predictions
                    ),
                    "macro_f1": f1_score(
                        val_data["sentiment"],
                        predictions,
                        average="macro",
                    ),
                    "mixed_f1": report["mixed"]["f1-score"],
                }

    return results


def save_sentiment_model(model, config=FINAL_CONFIG):
    """Save the trained model and its metadata."""
    MODEL_DIR.mkdir(parents=True, exist_ok=True)

    model_artifact = {
        "model": model,
        "labels": LABELS,
        "config": config,
        "dataset": "BnSentMix",
    }

    joblib.dump(model_artifact, MODEL_PATH)

    return MODEL_PATH


def load_sentiment_model():
    """Load the saved sentiment model and metadata."""
    if not MODEL_PATH.exists():
        raise FileNotFoundError(
            "Sentiment model not found. Train and save it first."
        )

    return joblib.load(MODEL_PATH)


def train_and_save_final_model():
    """
    Train selected model on training + validation data.
    Keep test set excluded. Save final model for application use.
    """
    train_data, val_data, test_data = prepare_dataset()

    final_training_data = pd.concat(
        [train_data, val_data],
        ignore_index=True,
    )

    model = train_sentiment_model(
        final_training_data,
        word_ngram_range=FINAL_CONFIG["word_ngram_range"],
        char_ngram_range=FINAL_CONFIG["char_ngram_range"],
        c=FINAL_CONFIG["c"],
    )

    saved_path = save_sentiment_model(model)

    print("Final sentiment model trained and saved.")
    print("Training samples:", len(final_training_data))
    print("Test samples excluded:", len(test_data))
    print("Saved location:", saved_path)

    return model
