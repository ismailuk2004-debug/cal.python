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
    result = process_calculation("multiply", "4", "5")
    assert result == ("OK", 20, "")


def test_valid_division():
    result = process_calculation("divide", "10", "4")
    assert result == ("OK", 2.5, "")


def test_negative_numbers():
    assert process_calculation("multiply", "-2", "3") == ("OK", -6, "")


def test_decimal_numbers():
    assert process_calculation("add", "1.25", "2.5") == ("OK", 3.75, "")


def test_whitespace():
    assert process_calculation("subtract", " 5.5 ", " 2.25 ") == ("OK", 3.25, "")


def test_zero_operand():
    assert process_calculation("multiply", "0", "9") == ("OK", 0, "")


def test_zero_result():
    assert process_calculation("subtract", "4", "4") == ("OK", 0, "")


def test_unknown_operation():
    assert process_calculation("power", "2", "3") == ("ERROR", "", "UNKNOWN_OPERATION")


def test_invalid_number():
    assert process_calculation("add", "hello", "1") == ("ERROR", "", "INVALID_NUMBER")


def test_division_by_zero():
    assert process_calculation("divide", "9", "0") == ("ERROR", "", "DIVISION_BY_ZERO")


def test_unknown_operation_priority():
    assert process_calculation("power", "hello", "0") == ("ERROR", "", "UNKNOWN_OPERATION")


def test_invalid_number_priority():
    assert process_calculation("divide", "hello", "0") == ("ERROR", "", "INVALID_NUMBER")


def test_original_add():
    assert add(2, 3) == 5


def test_original_subtract():
    assert subtract(10, 4) == 6


def test_original_multiply():
    assert multiply(-2, 3) == -6


def test_original_divide():
    assert divide(10, 4) == 2.5

