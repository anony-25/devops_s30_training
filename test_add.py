from add import add
from add import multiply

def test_positive_numbers():
    assert add(10, 20) == 30


def test_negative_numbers():
    assert add(-10, -20) == -30


def test_zero():
    assert add(10, 0) == 10


def test_mixed_numbers():
    assert add(-10, 20) == 10


def test_decimal_numbers():
    assert add(1.5, 2.5) == 4.0

def test_multiply():
    assert multiply(5, 4) == 20