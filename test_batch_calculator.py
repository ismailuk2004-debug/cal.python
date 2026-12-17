from calculator import process_calculation

def test_valid_addition():
    result = process_calculation("5 + 3")
    assert result == 8
