# src/calculator/application/calculator_service.py

from calculator.domain import operations


class CalculatorService:
    def calculate(self, op: str, a: float, b: float) -> float:
        if op == "+":
            return operations.add(a, b)
        if op == "-":
            return operations.subtract(a, b)
        if op == "*":
            return operations.multiply(a, b)
        if op == "/":
            return operations.divide(a, b)
        raise ValueError("Invalid operation")
