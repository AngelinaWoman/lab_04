from functools import lru_cache
from algorithms.errors import InvalidInputError

def iterative(number):
    number_1 = 0
    number_2 = 1
    for i in range(number):
        number_1, number_2 = number_2, number_1 + number_2
    return number_1

@lru_cache(maxsize=None)
def recursive(number):
    if not isinstance(number, int) or number < 0:
        raise InvalidInputError("Число должно быть целым и неотрицательным")
    if number == 0:
        return 0
    elif number == 1:
        return 1
    else:
        return recursive(number - 1) + recursive(number - 2)