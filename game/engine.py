from typing import List, Optional
from game.state import GameState
from game.move import Move
from game.rules import get_legal_moves, apply_move_to_string


class GameEngine:
    def get_legal_moves(self, state: GameState) -> List[Move]:
        return get_legal_moves(state.string, state.current_player)

    def apply_move(self, state: GameState, move: Move) -> GameState:
        new_state = state.copy()
        old_string = new_state.string
        new_state.string = apply_move_to_string(old_string, move)

        new_state.scores[state.current_player] += move.score_change
        opp = state.opponent()
        new_state.scores[opp] += move.opponent_score_change

        new_state.history.append({
            "move_number": new_state.move_number + 1,
            "player": state.current_player,
            "pattern": move.pattern,
            "replacement": move.replacement,
            "position": move.position,
            "old_string": old_string,
            "new_string": new_state.string,
            "score_change": move.score_change,
            "opponent_score_change": move.opponent_score_change,
            "scores_after": dict(new_state.scores),
        })

        new_state.move_number += 1
        new_state.current_player = opp
        new_state = self._check_terminal(new_state)
        return new_state

    def _check_terminal(self, state: GameState) -> GameState:
        if len(state.string) <= 1:
            state.is_over = True
        elif not get_legal_moves(state.string, state.current_player):
            state.is_over = True

        if state.is_over:
            o_score = state.scores["O"]
            x_score = state.scores["X"]
            if o_score > x_score:
                state.winner = "O"
            elif x_score > o_score:
                state.winner = "X"
            else:
                state.winner = None

        return state

    def is_terminal(self, state: GameState) -> bool:
        return state.is_over

    def undo_last_move(self, state: GameState) -> Optional[GameState]:
        if not state.history:
            return None
        if len(state.history) < 1:
            return None
        entry = state.history[-1]
        new_state = state.copy()
        new_state.string = entry["old_string"]
        new_state.scores = dict(entry["scores_after"])
        new_state.scores[entry["player"]] -= entry["score_change"]
        opp = "X" if entry["player"] == "O" else "O"
        new_state.scores[opp] -= entry["opponent_score_change"]
        new_state.history = new_state.history[:-1]
        new_state.move_number -= 1
        new_state.current_player = entry["player"]
        new_state.is_over = False
        new_state.winner = None
        return new_state