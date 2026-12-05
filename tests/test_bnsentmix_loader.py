
import pandas as pd
import pytest

from backend.app.analysis.bnsentmix_loader import load_bnsentmix_dataset


def create_csv(tmp_path, data):
    path = tmp_path / "test_dataset.csv"
    pd.DataFrame(data).to_csv(path, index=False)
    return path


def test_loads_all_four_sentiments(tmp_path):
    path = create_csv(tmp_path, {
        "Sentence": [
            "This is wonderful",
            "This is terrible",
            "The meeting starts at 10",
            "Good idea but needs improvement",
        ],
        "Label": [0, 1, 2, 3],
    })

    df = load_bnsentmix_dataset(path)

    assert len(df) == 4
    assert set(df["sentiment"]) == {
        "positive", "negative", "neutral", "mixed"
    }


def test_removes_conflicting_label_sentences(tmp_path):
    path = create_csv(tmp_path, {
        "Sentence": [
            "This is good",
            "This is bad",
            "This is good",
        ],
        "Label": [0, 1, 1],
    })

    df = load_bnsentmix_dataset(path)

    assert len(df) == 1
    assert df.iloc[0]["sentiment"] == "negative"


def test_keeps_consistent_duplicates(tmp_path):
    path = create_csv(tmp_path, {
        "Sentence": [
            "This is good",
            "This is good",
        ],
        "Label": [0, 0],
    })

    df = load_bnsentmix_dataset(path)

    assert len(df) == 2


def test_rejects_invalid_labels(tmp_path):
    path = create_csv(tmp_path, {
        "Sentence": ["This is good"],
        "Label": [5],
    })

    with pytest.raises(ValueError, match="Invalid sentiment labels"):
        load_bnsentmix_dataset(path)


def test_rejects_missing_values(tmp_path):
    path = create_csv(tmp_path, {
        "Sentence": ["This is good", None],
        "Label": [0, 1],
    })

    with pytest.raises(ValueError, match="missing values"):
        load_bnsentmix_dataset(path)
