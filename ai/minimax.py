from typing import Optional, Tuple, List
from game.state import GameState
from game.move import Move
from game.engine import GameEngine
from game.rules import get_legal_moves
from ai.base import BaseAI
from ai.heuristic import evaluate_state
from ai.stats import SearchStats
import time


class MinimaxAI(BaseAI):
    def __init__(self, maximizing_player: str, depth: int = 4):
        super().__init__(maximizing_player, depth)
        self._engine = GameEngine()

    def search(self, state: GameState) -> Tuple[Optional[Move], float]:
        self.stats = SearchStats(algorithm="Minimax", depth_limit=self.depth)
        self.stats.start_timer()

        best_move, best_value, pv = self._minimax(state, self.depth, True, [])

        self.stats.stop_timer()
        self.stats.evaluation_score = best_value
        self.stats.principal_variation = pv
        return best_move, best_value

    def _minimax(
        self,
        state: GameState,
        depth: int,
        is_maximizing: bool,
        path: List[Move],
    ) -> Tuple[Optional[Move], float, List[Move]]:
        self.stats.nodes_explored += 1
        reached = self.depth - depth
        if reached > self.stats.max_depth_reached:
            self.stats.max_depth_reached = reached

        if state.is_over or depth == 0:
            return None, evaluate_state(state, self.maximizing_player), path

        moves = get_legal_moves(state.string, state.current_player)
        if not moves:
            return None, evaluate_state(state, self.maximizing_player), path

        moves = self._order_moves(moves, state)

        best_move = moves[0]
        best_pv = path

        if is_maximizing:
            best_value = float("-inf")
            for move in moves:
                child = self._engine.apply_move(state, move)
                _, child_value, child_pv = self._minimax(child, depth - 1, False, path + [move])
                if child_value > best_value or (child_value == best_value and move.score_change > best_move.score_change):
                    best_value = child_value
                    best_move = move
                    best_pv = child_pv
        else:
            best_value = float("inf")
            for move in moves:
                child = self._engine.apply_move(state, move)
                _, child_value, child_pv = self._minimax(child, depth - 1, True, path + [move])
                if child_value < best_value or (child_value == best_value and move.score_change > best_move.score_change):
                    best_value = child_value
                    best_move = move
                    best_pv = child_pv

        return best_move, best_value, best_pv
