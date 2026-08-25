import sys
import os

sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))

from word_count import count_words


def test_simple_sentence():
    assert count_words("hello world") == 2


def test_multiple_spaces():
    assert count_words("hello   world") == 2


def test_single_word():
    assert count_words("hello") == 1
