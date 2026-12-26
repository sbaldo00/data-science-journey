import pytest
from delay_metrics import classify_delay, calculate_delay_rate


def test_classify_delay_valid():
    assert classify_delay(0) == "On time"
    assert classify_delay(5) == "Minor delay"
    assert classify_delay(15) == "Minor delay"
    assert classify_delay(16) == "Major delay"
    assert classify_delay(45.5) == "Major delay"


def test_classify_delay_errors():
    with pytest.raises(ValueError):
        classify_delay(-1)
    with pytest.raises(TypeError):
        classify_delay("late")


def test_calculate_delay_rate_standard():
    assert calculate_delay_rate([0, 5, 15, 20, 30]) == 40.0
    assert calculate_delay_rate([0, 5, 10]) == 0.0
    assert calculate_delay_rate([20, 25]) == 100.0


def test_calculate_delay_rate_approx():
    assert calculate_delay_rate([0, 10, 20]) == pytest.approx(33.33, abs=0.01)


def test_calculate_delay_rate_custom_threshold():
    assert calculate_delay_rate([0, 5, 12, 20], threshold=10) == 50.0


def test_calculate_delay_rate_empty():
    with pytest.raises(ValueError):
        calculate_delay_rate([])
