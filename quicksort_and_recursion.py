import random
import time


# 01. Рекурсивная функция для вычисления n-го числа Фибоначчи
def fibonacci(n: int) -> int:
    if n < 0:
        raise ValueError("n должно быть неотрицательным числом")
    if n == 0:
        return 0
    if n == 1:
        return 1
    return fibonacci(n - 1) + fibonacci(n - 2)


# Вспомогательная функция для наглядного вывода стека вызовов при n = 5
def fibonacci_trace(n: int, depth: int = 0) -> int:
    indent = "  " * depth
    print(f"{indent}-> вызов fib({n})")
    if n <= 1:
        print(f"{indent}<- возврат {n} (базовый случай)")
        return n
    res = fibonacci_trace(n - 1, depth + 1) + fibonacci_trace(n - 2, depth + 1)
    print(f"{indent}<- возврат {res} для fib({n})")
    return res


# 02. Поиск максимального элемента методом «Разделяй и властвуй»
def find_max_divide_and_conquer(arr: list):
    if not arr:
        raise ValueError("Список не должен быть пустым")
    # Базовый случай: в подсписке остался один элемент
    if len(arr) == 1:
        return arr[0]

    # Разделяем список пополам
    mid = len(arr) // 2
    left_max = find_max_divide_and_conquer(arr[:mid])
    right_max = find_max_divide_and_conquer(arr[mid:])

    # Объединяем результаты
    return left_max if left_max > right_max else right_max


# 03. Быстрая сортировка (QuickSort)
def quick_sort(arr: list) -> list:
    # Базовый случай: списки длиной 0 или 1 уже отсортированы
    if len(arr) <= 1:
        return arr

    pivot = arr[len(arr) // 2]  # опорный элемент из середины
    left = [x for x in arr if x < pivot]
    middle = [x for x in arr if x == pivot]
    right = [x for x in arr if x > pivot]

    return quick_sort(left) + middle + quick_sort(right)


# Сортировка вставками (Insertion Sort) для сравнения в пункте 04
def insertion_sort(arr: list) -> list:
    data = arr.copy()
    for i in range(1, len(data)):
        key = data[i]
        j = i - 1
        while j >= 0 and data[j] > key:
            data[j + 1] = data[j]
            j -= 1
        data[j + 1] = key
    return data


if __name__ == "__main__":
    # Проверка 01
    print("=== 01. Число Фибоначчи и стек вызовов для n = 5 ===")
    result_fib = fibonacci_trace(5)
    print(f"Итоговое значение fib(5) = {result_fib}\n")

    # Проверка 02
    sample_nums = [14, 3, 98, 27, 5, 61, 42]
    print("=== 02. Максимум методом «Разделяй и властвуй» ===")
    print(f"Список: {sample_nums}")
    print(f"Максимальный элемент: {find_max_divide_and_conquer(sample_nums)}\n")

    # Проверка 03
    unsorted_list = [33, 10, 55, 71, 29, 3, 18, 42]
    print("=== 03. Пример быстрой сортировки (QuickSort) ===")
    print(f"До сортировки:    {unsorted_list}")
    print(f"После QuickSort:  {quick_sort(unsorted_list)}\n")

    # Проверка 04
    print("=== 04. Сравнение времени выполнения (QuickSort vs Insertion Sort) ===")
    sizes = [10, 100, 1000, 5000]
    iterations = 100  # число повторов для точности замера на маленьких списках
    random.seed(42)

    for size in sizes:
        test_data = [random.randint(1, 10000) for _ in range(size)]

        start = time.perf_counter()
        for _ in range(iterations):
            quick_sort(test_data)
        qs_time = (time.perf_counter() - start) / iterations * 1000  # в мс

        start = time.perf_counter()
        for _ in range(iterations):
            insertion_sort(test_data)
        ins_time = (time.perf_counter() - start) / iterations * 1000  # в мс

        print(
            f"Размер {size:4d} | "
            f"QuickSort: {qs_time:7.4f} мс | "
            f"Insertion Sort: {ins_time:8.4f} мс"
        )
