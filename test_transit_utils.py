import pytest
from transit_utils import kmh_to_ms

def test_standard_speeds():
    assert kmh_to_ms(0) == 0.0
    assert kmh_to_ms(90) == 25.0
    assert kmh_to_ms(108) == 30.0


def test_decimal_speed():
    assert kmh_to_ms(100) == pytest.approx(27.78, abs=0.01)


def test_invalid_type():
    with pytest.raises(TypeError):
        kmh_to_ms("fast")




