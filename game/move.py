from dataclasses import dataclass


@dataclass(frozen=True)
class Move:
    position: int
    pattern: str
    replacement: str
    score_change: int
    opponent_score_change: int

    @property
    def player(self) -> str:
        return "O" if self.replacement == "O" else "X"

    def describe(self) -> str:
        return f"{self.pattern}->{self.replacement} at pos {self.position}"
