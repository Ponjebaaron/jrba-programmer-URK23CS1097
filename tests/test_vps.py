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
