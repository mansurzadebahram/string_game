import json
from datetime import datetime
from typing import Optional
from game.state import GameState


def export_game(state: GameState, human_player: str, ai_player: str,
                algorithm: str, depth: int) -> dict:
    """Build a complete game record from the finished/in-progress state."""
    history = state.history

    initial_string = history[0]["old_string"] if history else state.string

    moves = []
    for entry in history:
        moves.append({
            "move_number":           entry["move_number"],
            "player":                entry["player"],
            "pattern":               entry["pattern"],
            "replacement":           entry["replacement"],
            "position":              entry["position"],
            "string_before":         entry["old_string"],
            "string_after":          entry["new_string"],
            "score_change":          entry["score_change"],
            "opponent_score_change": entry["opponent_score_change"],
            "scores_after": {
                "O": entry["scores_after"]["O"],
                "X": entry["scores_after"]["X"],
            },
        })

    record = {
        "meta": {
            "exported_at":  datetime.now().isoformat(timespec="seconds"),
            "algorithm":    algorithm,
            "search_depth": depth,
            "human_player": human_player,
            "ai_player":    ai_player,
        },
        "game": {
            "initial_string": initial_string,
            "final_string":   state.string,
            "total_moves":    state.move_number,
            "is_over":        state.is_over,
            "winner":         state.winner,
            "final_scores": {
                "O": state.scores["O"],
                "X": state.scores["X"],
            },
        },
        "moves": moves,
    }
    return record


def save_to_file(record: dict, filepath: str) -> None:
    """Write the game record to a JSON file."""
    with open(filepath, "w", encoding="utf-8") as f:
        json.dump(record, f, indent=2, ensure_ascii=False)


def load_from_file(filepath: str) -> dict:
    """Load a game record from a JSON file. Returns the raw dict."""
    with open(filepath, "r", encoding="utf-8") as f:
        return json.load(f)


def validate_record(record: dict) -> tuple[bool, str]:
    """Basic structural validation. Returns (ok, error_message)."""
    required_top = {"meta", "game", "moves"}
    if not required_top.issubset(record):
        missing = required_top - record.keys()
        return False, f"Missing top-level keys: {missing}"

    required_game = {"initial_string", "final_string", "total_moves",
                     "is_over", "winner", "final_scores"}
    if not required_game.issubset(record["game"]):
        missing = required_game - record["game"].keys()
        return False, f"Missing game keys: {missing}"

    if not isinstance(record["moves"], list):
        return False, "'moves' must be a list"

    return True, ""