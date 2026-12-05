class Algorithms:
    @staticmethod
    def find_min_positive(numbers: list[float]) -> float:
        """Пошук мінімального елемента в масиві додатних чисел."""
        if not isinstance(numbers, list) or len(numbers) == 0:
            raise ValueError("Масив не повинен бути порожнім.")
        if any(not isinstance(x, (int, float)) or isinstance(x, bool) or x <= 0 for x in numbers):
            raise ValueError("Усі елементи масиву повинні бути додатними числами.")
        return min(numbers)

    @staticmethod
    def sum_negative(numbers: list[float]) -> float:
        """Обчислення суми елементів масиву з від'ємних чисел."""
        if not isinstance(numbers, list) or len(numbers) == 0:
            raise ValueError("Масив не повинен бути порожнім.")
        if any(not isinstance(x, (int, float)) or isinstance(x, bool) or x >= 0 for x in numbers):
            raise ValueError("Усі елементи масиву повинні бути від'ємними числами.")
        return sum(numbers)

    @staticmethod
    def fibonacci(n: int) -> int:
        """Обчислення N-го елемента послідовності Фібоначчі (нумерація з 0)."""
        if not isinstance(n, int) or isinstance(n, bool) or n < 0:
            raise ValueError("N повинно бути цілим невід'ємним числом.")
        if n == 0:
            return 0
        if n == 1:
            return 1
        a, b = 0, 1
        for _ in range(2, n + 1):
            a, b = b, a + b
        return b

    @staticmethod
    def calculate_current(voltage: float, resistance: float) -> float:
        """Обчислення сили струму на ділянці електричного кола: I = U / R."""
        if not isinstance(voltage, (int, float)) or not isinstance(resistance, (int, float)):
            raise TypeError("Напруга та опір повинні бути числами.")
        if resistance == 0:
            raise ZeroDivisionError("Опір не може дорівнювати нулю.")
        if resistance < 0:
            raise ValueError("Опір не може бути від'ємним.")
        return voltage / resistance