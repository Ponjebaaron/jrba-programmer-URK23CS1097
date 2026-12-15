import pytest
from billing import round_up_kg


@pytest.mark.parametrize(
    "weight, expected",
    [
        (2.3, 3),
        (0.2, 1),
        (4, 4),
        (1.1, 2),
    ],
)
def test_round_up_kg(weight, expected):
    assert round_up_kg(weight) == expected

from billing import chargeable_weight


def test_chargeable_weight_uses_volumetric_when_higher():
    assert chargeable_weight(2, 40, 30, 20) == 5


def test_chargeable_weight_uses_actual_when_higher():
    assert chargeable_weight(7.2, 10, 10, 10) == 8
