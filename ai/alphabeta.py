from typing import Optional, Tuple, List
from game.state import GameState
from game.move import Move
from game.engine import GameEngine
from game.rules import get_legal_moves
from ai.base import BaseAI
from ai.heuristic import evaluate_state
from ai.stats import SearchStats


class AlphaBetaAI(BaseAI):
    def __init__(self, maximizing_player: str, depth: int = 4):
        super().__init__(maximizing_player, depth)
        self._engine = GameEngine()

    def search(self, state: GameState) -> Tuple[Optional[Move], float]:
        self.stats = SearchStats(algorithm="Alpha-Beta", depth_limit=self.depth)
        self.stats.start_timer()

        best_move, best_value, pv = self._alphabeta(
            state, self.depth, float("-inf"), float("inf"), True, []
        )

        self.stats.stop_timer()
        self.stats.evaluation_score = best_value
        self.stats.principal_variation = pv
        return best_move, best_value

    def _alphabeta(
        self,
        state: GameState,
        depth: int,
        alpha: float,
        beta: float,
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
                _, child_value, child_pv = self._alphabeta(
                    child, depth - 1, alpha, beta, False, path + [move]
                )
                if child_value > best_value or (child_value == best_value and move.score_change > best_move.score_change):
                    best_value = child_value
                    best_move = move
                    best_pv = child_pv
                alpha = max(alpha, best_value)
                if alpha >= beta:
                    self.stats.pruned_branches += 1
                    break
        else:
            best_value = float("inf")
            for move in moves:
                child = self._engine.apply_move(state, move)
                _, child_value, child_pv = self._alphabeta(
                    child, depth - 1, alpha, beta, True, path + [move]
                )
                if child_value < best_value or (child_value == best_value and move.score_change > best_move.score_change):
                    best_value = child_value
                    best_move = move
                    best_pv = child_pv
                beta = min(beta, best_value)
                if alpha >= beta:
                    self.stats.pruned_branches += 1
                    break

        return best_move, best_value, best_pv
