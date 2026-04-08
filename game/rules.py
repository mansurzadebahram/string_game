import random
from typing import List
from game.move import Move


O_RULES: List[tuple[str, str, int, int]] = [
    ("XX", "O", 2, 0),
    ("XO", "O", 0, -1),
]

X_RULES: List[tuple[str, str, int, int]] = [
    ("OO", "X", 2, 0),
    ("OX", "X", 0, -1),
]


def generate_initial_string(length: int) -> str:
    if not (15 <= length <= 25):
        raise ValueError(f"Length must be between 15 and 25, got {length}")
    return "".join(random.choice("XO") for _ in range(length))


def get_legal_moves(string: str, current_player: str) -> List[Move]:
    rules = O_RULES if current_player == "O" else X_RULES
    moves = []
    for i in range(len(string) - 1):
        pair = string[i:i+2]
        for pattern, replacement, score_change, opp_change in rules:
            if pair == pattern:
                moves.append(Move(
                    position=i,
                    pattern=pattern,
                    replacement=replacement,
                    score_change=score_change,
                    opponent_score_change=opp_change,
                ))
    return moves


def apply_move_to_string(string: str, move: Move) -> str:
    return string[:move.position] + move.replacement + string[move.position + 2:]
