from calculator.application.calculator_service import CalculatorService


def test_service_add() -> None:
    service = CalculatorService()
    assert service.calculate("+", 1, 2) == 3
