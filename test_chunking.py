import pytest
from chunking import split_text

def test_overlap_one():
    assert split_text("abcdefghij", 4, 1) == ['abcd', 'defg', 'ghij']

def test_overlap_zero():
    assert split_text("abcdefghij", 4, 0) == ['abcd', 'efgh', 'ij']

def test_overlap_two():
    assert split_text("abcdefghij", 5, 2) == ['abcde', 'defgh', 'ghij']

def test_empty_string():
    assert split_text("", 4, 0) == []

def test_bigger_chunk():
    assert split_text("abc", 10, 2) == ["abc"]

def test_chunk_equal():
    assert split_text("abcd", 4, 2) == ["abcd"]

def test_overlap_lower_zero():
    with pytest.raises(ValueError):
        split_text("abcdefghij", 4, -2)

def test_overlap_too_big():
    with pytest.raises(ValueError):
        split_text("abcdefghij", 4, 22)