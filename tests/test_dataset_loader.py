
from backend.app.analysis.dataset_loader import load_sentiment_dataset


def test_dataset_loads_successfully():
    df = load_sentiment_dataset()
    assert not df.empty


def test_dataset_has_required_columns():
    df = load_sentiment_dataset()
    assert list(df.columns) == ["text", "sentiment"]


def test_dataset_has_three_sentiments():
    df = load_sentiment_dataset()

    assert set(df["sentiment"].unique()) == {
        "positive",
        "negative",
        "neutral",
    }


def test_dataset_contains_cleaned_text():
    df = load_sentiment_dataset()

    assert all(df["text"] == df["text"].str.lower())
    assert all(df["text"].str.strip() != "")


def test_dataset_contains_expected_number_of_sentences():
    df = load_sentiment_dataset()

    assert len(df) == 6000
