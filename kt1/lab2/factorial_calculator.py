class FactorialCalculator:
    """Класс для вычисления факториала, двойного факториала и размещений."""

    @staticmethod
    def _validate_non_negative_int(value: int, name: str = "n") -> None:
        """Проверка, что аргумент является неотрицательным целым числом."""
        if isinstance(value, bool) or not isinstance(value, int):
            raise TypeError(f"Параметр {name} должен быть целым числом")
        if value < 0:
            raise ValueError(f"Параметр {name} не может быть отрицательным")

    @classmethod
    def factorial(cls, n: int) -> int:
        """Вычисление факториала n! итеративным способом."""
        cls._validate_non_negative_int(n, "n")
        result = 1
        for i in range(2, n + 1):
            result *= i
        return result

    @classmethod
    def double_factorial(cls, n: int) -> int:
        """Вычисление двойного факториала n!!."""
        cls._validate_non_negative_int(n, "n")
        result = 1
        for i in range(n, 1, -2):
            result *= i
        return result

    @classmethod
    def permutations(cls, n: int, k: int) -> int:
        """Вычисление числа размещений A(n, k) = n! / (n - k)!."""
        cls._validate_non_negative_int(n, "n")
        cls._validate_non_negative_int(k, "k")
        if k > n:
            raise ValueError("Параметр k не может превышать n")
        return cls.factorial(n) // cls.factorial(n - k)
