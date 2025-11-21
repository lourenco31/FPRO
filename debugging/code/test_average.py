# Example to be used with pytest
def average(values):
    return sum(values) / len(values)

def test_average_basic():
    assert average([2, 4, 6]) == 4

def test_average_single_value():
    assert average([10]) == 9