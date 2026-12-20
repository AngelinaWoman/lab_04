import pytest

from algorithms.errors import EmptyStackError
from algorithms.stack import Stack


def test_empty_stack():
    stack = Stack()
    assert len(stack) == 0
    assert not stack


def test_push_pop():
    stack = Stack()
    stack.push(1)
    stack.push(2)
    assert len(stack) == 2
    assert stack
    assert stack.pop() == 2
    assert stack.pop() == 1
    assert len(stack) == 0


def test_pop_peek_empty_stack():
    stack = Stack()
    with pytest.raises(EmptyStackError):
        stack.pop()
    with pytest.raises(EmptyStackError):
        stack.peek()
