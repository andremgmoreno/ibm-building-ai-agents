from tools import add, calculate_tip, multiply, subtract


def test_add_tool() -> None:
    assert add.invoke({"a": 3, "b": 2}) == 5


def test_subtract_tool() -> None:
    assert subtract.invoke({"a": 10, "b": 3}) == 7


def test_multiply_tool() -> None:
    assert multiply.invoke({"a": 3, "b": 4}) == 12


def test_calculate_tip_tool() -> None:
    assert calculate_tip.invoke(
        {"total_bill": 120.0, "tip_percent": 15.0}
    ) == 18.0
