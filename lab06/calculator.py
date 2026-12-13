from math import isqrt


class Calculator:
    @staticmethod
    def add(a, b):
        return a + b

    @staticmethod
    def divide(a, b):
        if b == 0:
            raise ZeroDivisionError("Делить на ноль нельзя")
        return a / b

    @staticmethod
    def is_prime_number(number: int) -> bool:
        if number < 2:
            return False
        return all(number % factor for factor in range(2, isqrt(number) + 1))
