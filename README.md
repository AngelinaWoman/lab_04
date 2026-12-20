# Лабораторная работа №4

Устанавливаемый пакет с алгоритмами, структурой данных, генераторами тестовых наборов и
benchmark

## Установка

Создание виртуального окружения:

```bash
# Linux / macOS
python3 -m venv venv

# Windows
python -m venv venv
```

Активация виртуального окружения:

```bash
# Linux / macOS
source venv/bin/activate

# Windows
venv\Scripts\Activate.ps1
```

Установка пакета и инструментов для проверки:

```bash
pip install -e .
pip install pytest
pip install ruff
```

## Использование

**Вычисление чисел Фибоначчи**

```python
from algorithms.fibonacci import iterative, recursive

result_1 = iterative(10)
result_2 = recursive(10)
```

**Сортировки**

```python
from algorithms.sorting import bubble_sort, quick_sort

sorted_list_1 = bubble_sort([5, 6, 2, 8, 3])
sorted_list_2 = quick_sort([5, 6, 2, 8, 3])
```

**Стек**

```python
from algorithms.stack import Stack

stack = Stack()
stack.push(1)
stack.push(2)
print(stack.pop())
print(stack.peek())
print(len(stack))
print(bool(stack))
```

**Генераторы тестовых наборов**

```python
from algorithms.generators import generate_random, generate_sorted

random_list = generate_random(6)
sorted_list = generate_sorted(6, 6)
```
## Ошибки

**InvalidInputError**
Вызывается при некорректных входных данных

**EmptyStackError**
Вызывается при операциях с пустым стеком

## Структура

```text
.gitignore
pyproject.toml
README.md
srс/algorithms/
    __init__.py
    benchmark.py
    errors.py
    fibonacci.py
    generators.py
    sorting.py
    stack.py
tests/
    test_fibonacci.py
    test_generators.py
    test_sorting.py
    test_stack.py
```

## Проверки

```bash
python -m pytest   # Запуск всех тестов
ruff check .       # Проверка стиля кода
ruff format .      # Автоформатирование кода
```

## Запуск бенчмарка

```bash
python3 -m algorithms.benchmark
```

## Результаты бенчмарка

| Размер | Пузырьковая | Быстрая |
|--------|-------------|---------|
| 100    | 0.00028     | 0.00020 |
| 1000   | 0.03474     | 0.00151 |
| 10000  | 5.47293     | 0.01134 |

### Анализ результатов

**Пузырьковая сортировка**
При увеличении размера списка в 10 раз время работы увеличивается примерно в 130-160 раз. Фактический рост немного превышает теоретический (сложность O(n^2), при увеличении n в 10 раз время должно расти в 100 раз)

**Быстрая сортировка**
При увеличении размера списка в 10 раз время работы увеличивается значительно меньше (примерно в 8 раз). Это так же меньше теоретического роста (сложность O(n log n), при увеличении n в 10 раз время должно расти в 15 раз)

### Вывод

Быстрая сортировка демонстрирует значительно лучшую производительность, что подтверждает её эффективность