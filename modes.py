"""Параметри двох режимів, затверджені на етапі 1."""

STANDARD = "standard"
QUICK = "quick"

MIN_PLAYERS = 2
MAX_PLAYERS = 4

# Таймери, секунди
TURN_SECONDS = 90           # лише в режимі «З таймером»
AUCTION_BID_SECONDS = 15    # в обох режимах
TRADE_REPLY_SECONDS = 30    # в обох режимах
DEBT_SECONDS = 90           # лише в режимі «З таймером»

MODES = {
    STANDARD: {
        "board_size": 40,
        "start_capital_options": (1500, 1200),
        "pass_start": 150,
        "round_limit": {2: 60, 3: 45, 4: 45},
        "levels": ("expansion_1", "expansion_2", "corporation"),
        "licenses": {"expansion": 16, "corporation": 12},
    },
    QUICK: {
        "board_size": 32,
        "start_capital_options": (1200, 800),
        "pass_start": 150,
        "round_limit": {2: 35, 3: 25, 4: 25},
        "levels": ("expansion_1", "corporation"),
        "licenses": None,  # у швидкому режимі ліміту немає
    },
}


def round_limit(mode, players):
    if not MIN_PLAYERS <= players <= MAX_PLAYERS:
        raise ValueError(f"Гра розрахована на {MIN_PLAYERS}–{MAX_PLAYERS} гравців")
    return MODES[mode]["round_limit"][players]
