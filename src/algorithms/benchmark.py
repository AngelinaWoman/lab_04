import time
from algorithms.sorting import bubble_sort, quick_sort
from algorithms.generators import generate_random, generate_sorted, generate_reversed, generate_nearly_sorted, generate_duplicates

def benchmark(sorting_algorithm, generator, size, seed=None):
    times = []
    lst = generator(size, seed)
    for _ in range(5):
        lst_copy = lst.copy()
        start = time.time()
        sorting_algorithm(lst_copy)
        end = time.time()
        times.append(end - start)
    return sum(times) / len(times)

if __name__ == "__main__":
    bubble_100 = benchmark(bubble_sort, generate_random, 100)
    bubble_1000 = benchmark(bubble_sort, generate_random, 1000)
    bubble_10000 = benchmark(bubble_sort, generate_random, 10000)
    quick_100 = benchmark(quick_sort, generate_random, 100)
    quick_1000 = benchmark(quick_sort, generate_random, 1000)
    quick_10000 = benchmark(quick_sort, generate_random, 10000)
    print("| Размер | Пузырьковая | Быстрая |")
    print("|--------|-------------|---------|")
    print(f"| 100    | {bubble_100:.5f}     | {quick_100:.5f} |")
    print(f"| 1000   | {bubble_1000:.5f}     | {quick_1000:.5f} |")
    print(f"| 10000  | {bubble_10000:.5f}     | {quick_10000:.5f} |")
