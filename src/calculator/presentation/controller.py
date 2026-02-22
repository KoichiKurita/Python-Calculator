from calculator.application.calculator_service import CalculatorService


class CalculatorController:
    def __init__(self) -> None:
        self.service = CalculatorService()

    def handle(self, op: str, a: float, b: float) -> float:
        return self.service.calculate(op, a, b)
