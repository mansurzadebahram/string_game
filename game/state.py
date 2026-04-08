from dataclasses import dataclass, field
from typing import Optional
from game.move import Move


@dataclass
class GameState:
    string: str
    scores: dict[str, int] = field(default_factory=lambda: {"O": 0, "X": 0})
    current_player: str = "O"
    move_number: int = 0
    history: list[dict] = field(default_factory=list)
    is_over: bool = False
    winner: Optional[str] = None

    def copy(self) -> "GameState":
        return GameState(
            string=self.string,
            scores=dict(self.scores),
            current_player=self.current_player,
            move_number=self.move_number,
            history=list(self.history),
            is_over=self.is_over,
            winner=self.winner,
        )

    def opponent(self) -> str:
        return "X" if self.current_player == "O" else "O"

    def score_diff(self, maximizing_player: str) -> int:
        opp = "X" if maximizing_player == "O" else "O"
        return self.scores[maximizing_player] - self.scores[opp]
