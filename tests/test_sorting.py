from algorithms.sorting import bubble_sort, quick_sort


def test_bubble_sort():
    assert bubble_sort([5, 3, 2, 7, 2, 1, 6]) == [1, 2, 2, 3, 5, 6, 7]


def test_quick_sort():
    assert quick_sort([5, 3, 2, 7, 2, 1, 6]) == [1, 2, 2, 3, 5, 6, 7]


def test_bubble_empty():
    assert bubble_sort([]) == []


def test_quick_empty():
    assert quick_sort([]) == []


def test_bubble_single():
    assert bubble_sort([1]) == [1]


def test_quick_single():
    assert quick_sort([1]) == [1]


def test_bubble_sorted():
    assert bubble_sort([1, 2, 3, 4, 5]) == [1, 2, 3, 4, 5]


def test_quick_sorted():
    assert quick_sort([1, 2, 3, 4, 5]) == [1, 2, 3, 4, 5]


def test_bubble_reversed():
    assert bubble_sort([5, 4, 3, 2, 1]) == [1, 2, 3, 4, 5]


def test_quick_reversed():
    assert quick_sort([5, 4, 3, 2, 1]) == [1, 2, 3, 4, 5]


def test_bubble_duplicates():
    assert bubble_sort([2, 2, 2, 1, 1]) == [1, 1, 2, 2, 2]


def test_quick_duplicates():
    assert quick_sort([2, 2, 2, 1, 1]) == [1, 1, 2, 2, 2]


def test_bubble_negative():
    assert bubble_sort([-4, -5, -3, -7, -1]) == [-7, -5, -4, -3, -1]


def test_quick_negative():
    assert quick_sort([-4, -5, -3, -7, -1]) == [-7, -5, -4, -3, -1]
