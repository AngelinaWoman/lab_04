import pytest

from algorithms.errors import InvalidInputError
from algorithms.fibonacci import iterative, recursive


def test_iterative():
    assert iterative(0) == 0
    assert iterative(1) == 1
    assert iterative(6) == 8


def test_recursive():
    assert iterative(0) == 0
    assert iterative(1) == 1
    assert iterative(6) == 8


def test_large():
    assert iterative(50) == 12586269025
    assert recursive(50) == 12586269025


def test_recursive_invalid():
    with pytest.raises(InvalidInputError):
        recursive(-1)
    with pytest.raises(InvalidInputError):
        recursive(1.5)
    with pytest.raises(InvalidInputError):
        recursive("ichwillnicht")
