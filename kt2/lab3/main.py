import sys


def process_array():
    """Анализ массива целых чисел: минимум, среднее и число положительных."""
    try:
        n_raw = input("Введите количество элементов N (1..100): ").strip()
        n = int(n_raw)
    except (ValueError, EOFError):
        print("Ошибка ввода")
        sys.exit(1)

    if n < 1 or n > 100:
        print("Ошибка ввода")
        sys.exit(1)

    try:
        raw_elements = input("Введите элементы через пробел: ").strip().split()
        numbers = [int(token) for token in raw_elements]
    except (ValueError, EOFError):
        print("Ошибка ввода")
        sys.exit(1)

    if len(numbers) != n:
        print("Ошибка ввода")
        sys.exit(1)

    min_val = numbers[0]
    total = 0
    positive_count = 0

    for value in numbers:
        total += value
        if value < min_val:
            min_val = value
        if value > 0:
            positive_count += 1

    avg = total / n
    print(f"Минимальный элемент: {min_val}")
    print(f"Среднее арифметическое: {avg:.2f}")
    if positive_count > 0:
        print(f"Количество положительных элементов: {positive_count}")
    else:
        print("Положительных элементов нет")


if __name__ == "__main__":
    process_array()
