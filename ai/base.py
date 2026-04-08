from abc import ABC, abstractmethod
from typing import Optional, Tuple
from game.state import GameState
from game.move import Move
from ai.stats import SearchStats


class BaseAI(ABC):
    def __init__(self, maximizing_player: str, depth: int = 4):
        self.maximizing_player = maximizing_player
        self.depth = depth
        self.stats = SearchStats()

    @abstractmethod
    def search(self, state: GameState) -> Tuple[Optional[Move], float]:
        pass

    def get_stats(self) -> SearchStats:
        return self.stats

    def _order_moves(self, moves, state):
        return sorted(moves, key=lambda m: m.score_change - m.opponent_score_change, reverse=True)
