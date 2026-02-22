import pytest
from calculator.domain import operations


def test_add() -> None:
    assert operations.add(2, 3) == 5


def test_divide_by_zero() -> None:
    with pytest.raises(ValueError):
        operations.divide(10, 0)
