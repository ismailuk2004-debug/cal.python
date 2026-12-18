import pytest
from batch_calculator import process_calculation
from calculator import add, subtract, multiply, divide


def test_valid_addition():
    result = process_calculation("add", "5", "3")
    assert result == ("OK", 8, "")


def test_valid_subtraction():
    result = process_calculation("subtract", "10", "4")
    assert result == ("OK", 6, "")


def test_valid_multiplication():
    # Add your multiplication assertion here.
    pass


def test_valid_division():
    # Add your division assertion here.
    pass


def test_negative_numbers():
    pass


def test_decimal_numbers():
    pass


def test_whitespace():
    pass


def test_zero_operand():
    pass


def test_zero_result():
    pass


def test_unknown_operation():
    pass


def test_invalid_number():
    pass


def test_division_by_zero():
    pass


def test_unknown_operation_priority():
    pass


def test_invalid_number_priority():
    pass


def test_original_add():
    pass


def test_original_subtract():
    pass


def test_original_multiply():
    pass


def test_original_divide():
    pass
from batch_calculator import process_calculation


def test_something_descriptive():
    # inputs are strings; choose your own values
    result = process_calculation("OPERATION", "A", "B")
    assert result == ("STATUS", EXPECTED_RESULT, "ERROR_CODE")

