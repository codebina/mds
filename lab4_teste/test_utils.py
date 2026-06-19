import pytest
from hypothesis import given, assume
from hypothesis import strategies as st
from utils import clamp, merge_sorted, parse_pair, unique_sorted

def test_clamp_normal():
    assert clamp(5, 1, 10) == 5
    assert clamp(0, 1, 10) == 1
    assert clamp(15, 1, 10) == 10
    assert clamp(1, 1, 10) == 1
    assert clamp(5, 5, 5) == 5

def test_merge_sorted_normal():
    assert merge_sorted([1, 3, 5], [2, 4, 6]) == [1, 2, 3, 4, 5, 6]
    assert merge_sorted([], [1, 2]) == [1, 2]
    assert merge_sorted([1, 1], [1, 2]) == [1, 1, 1, 2]

def test_parse_pair_valid():
    assert parse_pair("10:20") == (10, 20)

def test_parse_pair_failures():
    with pytest.raises(ValueError):
        parse_pair("hello")
    with pytest.raises(ValueError):
        parse_pair("1:2:3")

def test_unique_sorted_bug():
    assert unique_sorted([1, 1, 1]) == [1]

@given(st.integers(), st.integers(), st.integers())
def test_clamp_properties(x, lo, hi):
    assume(lo <= hi)
    result = clamp(x, lo, hi)
    assert lo <= result <= hi
    assert clamp(result, lo, hi) == result

@given(st.lists(st.integers()).map(sorted), st.lists(st.integers()).map(sorted))
def test_merge_sorted_properties(a, b):
    result = merge_sorted(a, b)
    assert result == sorted(result)
    assert len(result) == len(a) + len(b)
    assert sorted(result) == sorted(a + b)