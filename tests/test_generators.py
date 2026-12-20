from algorithms.generators import (
    generate_duplicates,
    generate_nearly_sorted,
    generate_random,
    generate_reversed,
    generate_sorted,
)


def test_random_size():
    assert len(generate_random(10)) == 10


def test_random_same_seed():
    assert generate_random(10, 67) == generate_random(10, 67)


def test_random_different_seed():
    assert generate_random(10, 67) != generate_random(10, 69)


def test_sorted():
    assert generate_sorted(5, 52) == sorted(generate_sorted(5, 52))


def test_reversed():
    assert generate_reversed(5, 7) == sorted(generate_reversed(5, 7), reverse=True)


def test_duplicates():
    assert len(set(generate_duplicates(1000))) < 20


def test_nearly_sorted():
    lst = generate_nearly_sorted(100)
    sorted_lst = sorted(lst)
    differences = 0
    for i in range(len(lst)):
        if lst[i] != sorted_lst[i]:
            differences += 1
    assert differences < 7
