from src.textutil import normalize_ws


def test_normalize_ws():
    assert normalize_ws("  a \t b ") == "a b"
