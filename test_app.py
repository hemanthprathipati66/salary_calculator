import pytest
from app import calculate_net_salary


def test_net_salary():
    assert calculate_net_salary(30000, 12000, 10) == 37800


def test_negative_salary():
    with pytest.raises(ValueError):
        calculate_net_salary(-1, 12000, 10)


def test_invalid_tax():
    with pytest.raises(ValueError):
        calculate_net_salary(30000, 12000, 150)