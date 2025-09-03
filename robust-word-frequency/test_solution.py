import pytest
from solution import top_n_words

def test_basic():
    text = "The the, apple! Apple; of... banana?"
    assert top_n_words(text, 2) == [('apple', 2), ('banana', 1)]

def test_empty():
    assert top_n_words("", 5) == []

def test_stopwords_only():
    assert top_n_words("the and of in on", 3) == []

def test_unicode_and_ties():
    text = "café cafe CAFÉ apple banana banana"
    out = top_n_words(text, 3)
    assert len(out) == 3
    assert out[0][0] in ('banana', 'café', 'cafe')

def test_limit():
    text = "a b c d e f g"
    assert top_n_words(text, 0) == []
    assert top_n_words(text, -1) == []

def test_long_string():
    text = "word " * 100000
    assert top_n_words(text, 1) == [('word', 100000)]