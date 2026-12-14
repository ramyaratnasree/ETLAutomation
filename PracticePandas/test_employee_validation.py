import pandas as pd
from employee_validation import validate_salary

def test_positive_salaries():
    df = pd.DataFrame({
        "salary": [30000, 40000, 50000]
    })

    assert validate_salary(df) == True


def test_negative_salary():
    df = pd.DataFrame({
        "salary": [30000, -5000, 50000]
    })

    assert validate_salary(df) == False


def test_zero_salary():
    df = pd.DataFrame({
        "salary": [30000, 0, 50000]
    })

    assert validate_salary(df) == False