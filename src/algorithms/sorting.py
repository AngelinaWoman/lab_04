from algorithms.errors import InvalidInputError


def bubble_sort(lst):
    if not isinstance(lst, list):
        raise InvalidInputError("Аргумент должен быть списком")
    lst_sorted = lst.copy()
    if len(lst_sorted) <= 1:
        return lst_sorted
    for i in range(len(lst_sorted) - 1):
        for j in range(len(lst_sorted) - i - 1):
            if lst_sorted[j] > lst_sorted[j + 1]:
                lst_sorted[j], lst_sorted[j + 1] = lst_sorted[j + 1], lst_sorted[j]
    return lst_sorted


def quick_sort(lst):
    if not isinstance(lst, list):
        raise InvalidInputError("Аргумент должен быть списком")
    lst_sorted = lst.copy()
    if len(lst_sorted) <= 1:
        return lst_sorted
    pivot = lst_sorted[0]
    less = [number for number in lst_sorted[1:] if number < pivot]
    equals = [pivot] + [number for number in lst_sorted[1:] if number == pivot]
    more = [number for number in lst_sorted[1:] if number > pivot]
    return quick_sort(less) + equals + quick_sort(more)
