import base64
import pytest

from utils import encode_image_base64, extract_score, get_score_class, format_model_name


def test_encode_image_base64_simple_bytes():
    data = b"hello world"
    encoded = encode_image_base64(data)
    assert encoded == base64.b64encode(data).decode('utf-8')


@pytest.mark.parametrize("text,expected", [
    ("Bendras įvertinimas: 8/10", 8.0),
    ("Bendras įvertinimas: 7.5/10", 7.5),
    ("Ką tik parašytas tekstas be balo", None),
])
def test_extract_score_various(text, expected):
    assert extract_score(text) == expected


def test_get_score_class_boundaries():
    assert get_score_class(8) == 'score-high'
    assert get_score_class(9.5) == 'score-high'
    assert get_score_class(6) == 'score-medium'
    assert get_score_class(6.9) == 'score-medium'
    assert get_score_class(5.99) == 'score-low'


def test_format_model_name_matches():
    assert format_model_name("Gemini (fast)") == "Gemini 2.0 Flash"
    assert format_model_name("Claude Haiku") == "Claude Sonnet 4"
    assert format_model_name("GPT (some label)") == "GPT-4o"
    assert format_model_name("UnknownModel") is None
