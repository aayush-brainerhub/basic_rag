import pytest
from app.tools import calculator

def test_calculator_valid():
    assert calculator.invoke({"expression": "2 + 2"}) == "4"
    assert calculator.invoke({"expression": "10 - 2 * 3"}) == "4"
    assert calculator.invoke({"expression": "2 ** 3"}) == "8"
    assert calculator.invoke({"expression": "-(3 + 2)"}) == "-5"

def test_calculator_unsafe():
    res = calculator.invoke({"expression": "__import__('os').system('echo vulnerable')"})
    assert "Error" in str(res) or "not supported" in str(res)

    res_attr = calculator.invoke({"expression": "abs.__class__"})
    assert "Error" in str(res_attr) or "not supported" in str(res_attr)
