# String Reduction Game — Minimax & Alpha-Beta

A desktop game where a human player competes against an AI opponent on a randomly generated string of `O` and `X` symbols. Built with **Python 3.11+** and **PySide6**.

The project doubles as a learning tool — after every AI move, live statistics show nodes explored, branches pruned, evaluation score, and computation time, making it easy to compare **Minimax** and **Alpha-Beta Pruning** side by side.

---

## Screenshot

> Start a game, make a few moves, and the Legal Moves panel, score tracker, and AI Analysis tab all update in real time.

---

## Game Rules

A string of `O` and `X` symbols is randomly generated at the start. Both players begin with **0 points**. O always moves first. On each turn the active player picks one adjacent pair and replaces it with a single symbol:

| Player | Pattern | Result | Effect |
|--------|---------|--------|--------|
| O | `XX` → `O` | O gains **+2 pts** |
| O | `XO` → `O` | X loses **1 pt** |
| X | `OO` → `X` | X gains **+2 pts** |
| X | `OX` → `X` | O loses **1 pt** |

Every move shortens the string by one character. The game ends when the current player has no legal moves or only one symbol remains. Higher score wins; equal scores are a draw.

---

## Features

- String length configurable from **15 to 25** symbols
- Play as **O** (goes first) or **X**
- Two AI algorithms: **Minimax** and **Alpha-Beta Pruning**
- Search depth configurable from **1 to 10**
- Live **AI Analysis** tab: nodes explored, pruned branches, eval score, time, principal variation
- **Move History** table with full before/after string snapshots
- **Undo** — reverts the last human + AI move pair
- Color-coded **Log** tab (INFO / AI / WARN / ERROR)
- Dark-themed UI with custom window icon — no external image assets required
- Fully responsive layout — works cleanly from 800 × 560 up to fullscreen

---

## Installation

**Requirements:** Python 3.11 or newer, pip

```bash
# 1. Clone the repository
git clone https://github.com/mansurzadebahram/string_game.git
cd string_game

# 2. Create and activate a virtual environment (recommended)
python -m venv .venv
source .venv/bin/activate      # Linux / macOS
.venv\Scripts\activate         # Windows

# 3. Install the only dependency
pip install PySide6

# 4. Run
python main.py
```

---

## How to Play

1. Set **String length**, choose your **symbol**, pick an **AI algorithm** and **search depth**, then click **▶ New Game**.
2. On your turn the **Legal Moves** tab shows every valid substitution as a clickable button. Click one to play.
3. The AI responds automatically. Check the **AI Analysis** tab to see search statistics for that move.
4. When no moves remain a winner banner appears and a dialog shows the final scores.

**Tips:**
- Depth **3–4** gives a competitive but beatable AI. Depth **7+** plays near-perfectly.
- Alpha-Beta at the same depth as Minimax always chooses the same move but explores up to **15× fewer nodes**.
- Use **Undo** to take back your last move and try a different line.

---

## Project Structure

```
string_game/
├── main.py                 Entry point
├── game/
│   ├── move.py             Move dataclass
│   ├── state.py            GameState dataclass
│   ├── rules.py            Substitution rules, string generation, legal move detection
│   ├── engine.py           apply_move, undo, terminal detection
│   └── exporter.py         JSON export and replay loader
├── ai/
│   ├── base.py             BaseAI abstract class + move ordering
│   ├── minimax.py          Pure Minimax search
│   ├── alphabeta.py        Minimax with Alpha-Beta Pruning
│   ├── heuristic.py        Static evaluation function
│   └── stats.py            SearchStats dataclass
└── ui/
    ├── main_window.py      QMainWindow — layout and game controller
    ├── widgets.py          Reusable components (ArrowSpinBox, MoveListWidget, …)
    ├── dialogs.py          Game-over modal dialog
    └── styles.py           Qt Style Sheets — dark theme and symbol colors
```

---

## AI Algorithms

### Minimax
Explores the full game tree to the configured depth, alternating between a maximising player (AI) and a minimising player (human). Terminal states return ±10 000; non-terminal states use a weighted heuristic. Complexity: **O(b^d)**.

### Alpha-Beta Pruning
Produces the exact same move as Minimax but maintains α and β bounds to skip branches that cannot affect the result. With move ordering applied, it consistently explores **5–15× fewer nodes** at the same depth. Best-case complexity: **O(b^(d/2))**.

### Heuristic (at depth limit)

| Component | Weight |
|-----------|--------|
| Score difference (me − opponent) | ×10.0 |
| My legal move count | ×2.0 |
| Opponent legal move count | ×−1.5 |
| Gain-potential difference | ×1.0 |
| String length | ×0.5 |

Terminal states short-circuit the formula and return **±10 000**, ensuring the AI always prefers a certain win over any heuristic estimate.

---

## Changelog

### Recent fixes & improvements
- Added **Export JSON** and **Load Replay** — save any game to a `.json` file and reload it later to review the full move history, scores, and result
- Replaced native `QSpinBox` with a custom `ArrowSpinBox` (`‹ value ›`) to fix platform-specific button rendering
- Removed score floor clamping — scores can now go negative as the rules intend
- Log panel expands to fill available space instead of being capped at 120 px
- Added a procedurally drawn window icon (O/X motif, no external file)
- Responsive splitter layout — right panel absorbs all extra space on resize
- Move buttons in the Legal Moves tab stay vertically centered regardless of move count

---

## Possible Future Improvements

- Iterative deepening with a time budget instead of fixed depth
- Transposition table to cache repeated positions
- Minimax vs Alpha-Beta head-to-head comparison mode
- Tile-slide animation when a move is applied
- Opening book for common starting string patterns

---

## License

MIT — see [LICENSE](LICENSE) for details.

---

*Developed by [mansurzadebahram](https://github.com/mansurzadebahram)*
