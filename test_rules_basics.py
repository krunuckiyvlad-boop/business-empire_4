import pytest

from game.modes import MODES, QUICK, STANDARD, round_limit
from game.rooms import generate_room_code, is_valid_room_code


def test_round_limits():
    assert round_limit(STANDARD, 4) == 45
    assert round_limit(STANDARD, 2) == 60
    assert round_limit(QUICK, 3) == 25
    assert round_limit(QUICK, 2) == 35


def test_only_2_to_4_players():
    with pytest.raises(ValueError):
        round_limit(STANDARD, 5)


def test_licenses_only_in_standard():
    assert MODES[STANDARD]["licenses"] == {"expansion": 16, "corporation": 12}
    assert MODES[QUICK]["licenses"] is None


def test_room_code():
    for _ in range(200):
        assert is_valid_room_code(generate_room_code())
    assert not is_valid_room_code("ABC10O")
