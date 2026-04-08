from game.state import GameState
from game.rules import get_legal_moves


SCORE_DIFF_WEIGHT = 10.0
MOBILITY_WEIGHT = 2.0
OPPONENT_MOBILITY_WEIGHT = -1.5
GAIN_POTENTIAL_WEIGHT = 1.0
STRING_LENGTH_WEIGHT = 0.5


def _count_gain_moves(string: str, player: str) -> int:
    rules = [("XX", "O", 2), ("XO", "O", 0)] if player == "O" else [("OO", "X", 2), ("OX", "X", 0)]
    return sum(
        1 for i in range(len(string) - 1)
        for pattern, _, gain in rules
        if string[i:i+2] == pattern and gain > 0
    )


def _count_penalty_moves(string: str, player: str) -> int:
    rules = [("XX", "O", 2), ("XO", "O", 0)] if player == "O" else [("OO", "X", 2), ("OX", "X", 0)]
    return sum(
        1 for i in range(len(string) - 1)
        for pattern, _, gain in rules
        if string[i:i+2] == pattern and gain == 0
    )


def evaluate_state(state: GameState, maximizing_player: str) -> float:
    if state.is_over:
        if state.winner == maximizing_player:
            return 10000.0
        elif state.winner is None:
            return 0.0
        else:
            return -10000.0

    opponent = "X" if maximizing_player == "O" else "O"

    score_diff = state.scores[maximizing_player] - state.scores[opponent]

    my_moves = get_legal_moves(state.string, maximizing_player)
    opp_moves = get_legal_moves(state.string, opponent)

    my_mobility = len(my_moves)
    opp_mobility = len(opp_moves)

    my_gain_potential = _count_gain_moves(state.string, maximizing_player)
    opp_gain_potential = _count_gain_moves(state.string, opponent)

    gain_potential_diff = my_gain_potential - opp_gain_potential

    string_length_factor = len(state.string) * STRING_LENGTH_WEIGHT

    value = (
        SCORE_DIFF_WEIGHT * score_diff
        + MOBILITY_WEIGHT * my_mobility
        + OPPONENT_MOBILITY_WEIGHT * opp_mobility
        + GAIN_POTENTIAL_WEIGHT * gain_potential_diff
        + string_length_factor
    )

    return value
