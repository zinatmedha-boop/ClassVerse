
from backend.app.analysis.preprocessing import preprocess_text


def test_lowercase():
    assert preprocess_text("AMI BHALO") == "ami bhalo"


def test_preserve_negation():
    assert preprocess_text("ami bhalo na") == "ami bhalo na"


def test_remove_punctuation():
    assert preprocess_text("onek bhalo!!!") == "onek bhalo"


def test_remove_url():
    assert preprocess_text("bhalo https://example.com") == "bhalo"


def test_normalize_whitespace():
    assert preprocess_text("onek   bhalo") == "onek bhalo"


def test_empty_input():
    assert preprocess_text("") == ""


def test_non_string_input():
    assert preprocess_text(None) == ""

def test_normalize_valo():
    assert preprocess_text("ami valo achi") == "ami bhalo achi"


def test_normalize_bhaalo():
    assert preprocess_text("ami bhaalo achi") == "ami bhalo achi"


def test_preserve_negation_after_normalization():
    assert preprocess_text("ami valo na") == "ami bhalo na"


def test_do_not_change_unrelated_words():
    assert preprocess_text("ami valobashi") == "ami valobashi"