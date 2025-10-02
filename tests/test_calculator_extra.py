import pytest
from python_project import calculator as calc

def test_divide_raises_on_zero_when_not_safe():
    with pytest.raises(ZeroDivisionError):
        calc.divide(10, 0)

def test_multiply_negative_negative_branch():
    assert calc.multiply(-3, -4) == 12

def test_grade_boundaries():
    assert calc.grade(90) == 'A'
    assert calc.grade(89) == 'B'
    assert calc.grade(70) == 'C'
    assert calc.grade(60) == 'D'
    assert calc.grade(59) == 'F'
