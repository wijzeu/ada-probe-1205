from tests.context import collect
from src.textutil import collapse_spaces, word_count


def test_collapse_spaces():
    assert collapse_spaces("  a   b \n c ") == "a b c"


def test_word_count():
    assert word_count("one two  three") == 3


def test_collect():
    assert collect() is True
