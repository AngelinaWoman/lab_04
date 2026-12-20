import random


def generate_random(size, seed=None):
    random_number = random.Random(seed)
    return [random_number.randint(-100, 100) for _ in range(size)]


def generate_sorted(size, seed=None):
    random_number = random.Random(seed)
    return sorted([random_number.randint(-100, 100) for _ in range(size)])


def generate_reversed(size, seed=None):
    random_number = random.Random(seed)
    return sorted([random_number.randint(-100, 100) for _ in range(size)])[::-1]


def generate_nearly_sorted(size, seed=None):
    random_number = random.Random(seed)
    random_sorted = sorted([random_number.randint(-100, 100) for _ in range(size)])
    for _ in range(3):
        random_index_1 = random_number.randint(0, size - 1)
        random_index_2 = random_number.randint(0, size - 1)
        random_sorted[random_index_1], random_sorted[random_index_2] = (
            random_sorted[random_index_2],
            random_sorted[random_index_1],
        )
    return random_sorted


def generate_duplicates(size, seed=None):
    random_number = random.Random(seed)
    return [random_number.randint(0, 5) for _ in range(size)]
