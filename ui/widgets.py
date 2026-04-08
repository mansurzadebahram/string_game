from PySide6.QtWidgets import (
    QWidget, QHBoxLayout, QVBoxLayout, QLabel, QPushButton,
    QScrollArea, QSizePolicy, QTableWidget, QTableWidgetItem,
    QHeaderView, QTextEdit, QFrame, QGroupBox, QGridLayout
)
from PySide6.QtCore import Qt, Signal, QSize
from PySide6.QtGui import QFont

from ui.styles import (
    SYMBOL_O_STYLE, SYMBOL_X_STYLE,
    SYMBOL_O_HIGHLIGHT_STYLE, SYMBOL_X_HIGHLIGHT_STYLE,
    MOVE_BUTTON_O_STYLE, MOVE_BUTTON_X_STYLE,
    ARROW_SPIN_BTN_STYLE, ARROW_SPIN_LABEL_STYLE,
)
from game.move import Move
from game.state import GameState
from typing import List, Optional


class ArrowSpinBox(QWidget):
    """Custom stepper: ‹  value  › — no QSpinBox, no platform quirks."""
    valueChanged = Signal(int)

    def __init__(self, minimum: int = 0, maximum: int = 100,
                 value: int = 0, parent=None):
        super().__init__(parent)
        self._min = minimum
        self._max = maximum
        self._value = max(minimum, min(maximum, value))

        layout = QHBoxLayout(self)
        layout.setContentsMargins(0, 0, 0, 0)
        layout.setSpacing(4)

        self._btn_left = QPushButton("‹")
        self._btn_left.setStyleSheet(ARROW_SPIN_BTN_STYLE)
        self._btn_left.setFixedSize(32, 32)
        self._btn_left.setCursor(Qt.PointingHandCursor)
        self._btn_left.clicked.connect(self._decrement)

        self._lbl = QLabel(str(self._value))
        self._lbl.setStyleSheet(ARROW_SPIN_LABEL_STYLE)
        self._lbl.setAlignment(Qt.AlignCenter)
        self._lbl.setMinimumWidth(38)

        self._btn_right = QPushButton("›")
        self._btn_right.setStyleSheet(ARROW_SPIN_BTN_STYLE)
        self._btn_right.setFixedSize(32, 32)
        self._btn_right.setCursor(Qt.PointingHandCursor)
        self._btn_right.clicked.connect(self._increment)

        layout.addWidget(self._btn_left)
        layout.addWidget(self._lbl)
        layout.addWidget(self._btn_right)

        self._refresh_buttons()

    def _refresh_buttons(self):
        self._btn_left.setEnabled(self._value > self._min)
        self._btn_right.setEnabled(self._value < self._max)

    def _decrement(self):
        if self._value > self._min:
            self._value -= 1
            self._lbl.setText(str(self._value))
            self._refresh_buttons()
            self.valueChanged.emit(self._value)

    def _increment(self):
        if self._value < self._max:
            self._value += 1
            self._lbl.setText(str(self._value))
            self._refresh_buttons()
            self.valueChanged.emit(self._value)

    def value(self) -> int:
        return self._value

    def setValue(self, v: int):
        self._value = max(self._min, min(self._max, v))
        self._lbl.setText(str(self._value))
        self._refresh_buttons()

    def setRange(self, minimum: int, maximum: int):
        self._min = minimum
        self._max = maximum
        self._value = max(minimum, min(maximum, self._value))
        self._lbl.setText(str(self._value))
        self._refresh_buttons()


class StringDisplayWidget(QWidget):
    move_selected = Signal(int)

    def __init__(self, parent=None):
        super().__init__(parent)
        self._layout = QHBoxLayout(self)
        self._layout.setSpacing(4)
        self._layout.setContentsMargins(8, 8, 8, 8)
        self._symbol_labels: List[QLabel] = []
        self._highlight_positions: set = set()

    def update_string(self, string: str, highlight_positions: Optional[set] = None):
        self._highlight_positions = highlight_positions or set()
        for label in self._symbol_labels:
            self._layout.removeWidget(label)
            label.deleteLater()
        self._symbol_labels.clear()

        for i, ch in enumerate(string):
            label = QLabel(ch)
            label.setAlignment(Qt.AlignCenter)
            is_highlighted = i in self._highlight_positions
            if ch == "O":
                label.setStyleSheet(SYMBOL_O_HIGHLIGHT_STYLE if is_highlighted else SYMBOL_O_STYLE)
            else:
                label.setStyleSheet(SYMBOL_X_HIGHLIGHT_STYLE if is_highlighted else SYMBOL_X_STYLE)
            self._layout.addWidget(label)
            self._symbol_labels.append(label)

        self._layout.addStretch()

    def clear(self):
        for label in self._symbol_labels:
            self._layout.removeWidget(label)
            label.deleteLater()
        self._symbol_labels.clear()


class MoveListWidget(QWidget):
    move_chosen = Signal(object)

    def __init__(self, parent=None):
        super().__init__(parent)
        # Outer layout: top stretch + inner content + bottom stretch = keeps buttons centered
        self._outer = QVBoxLayout(self)
        self._outer.setSpacing(0)
        self._outer.setContentsMargins(8, 8, 8, 8)

        self._top_spacer = self._outer.addStretch(1)

        self._inner = QVBoxLayout()
        self._inner.setSpacing(6)
        self._inner.setAlignment(Qt.AlignHCenter)
        self._outer.addLayout(self._inner)

        self._bottom_spacer = self._outer.addStretch(1)

        self._buttons: List[QPushButton] = []

    def set_moves(self, moves: List[Move], player: str):
        for btn in self._buttons:
            self._inner.removeWidget(btn)
            btn.deleteLater()
        self._buttons.clear()

        style = MOVE_BUTTON_O_STYLE if player == "O" else MOVE_BUTTON_X_STYLE

        for move in moves:
            text = f"[{move.position}]  {move.pattern} → {move.replacement}"
            if move.score_change > 0:
                text += f"    +{move.score_change} pts"
            elif move.opponent_score_change < 0:
                text += f"    opp {move.opponent_score_change} pts"

            btn = QPushButton(text)
            btn.setStyleSheet(style)
            btn.setCursor(Qt.PointingHandCursor)
            btn.setSizePolicy(QSizePolicy.Expanding, QSizePolicy.Fixed)
            btn.clicked.connect(lambda checked, m=move: self.move_chosen.emit(m))
            self._inner.addWidget(btn)
            self._buttons.append(btn)

    def clear(self):
        for btn in self._buttons:
            self._inner.removeWidget(btn)
            btn.deleteLater()
        self._buttons.clear()


class HistoryTableWidget(QTableWidget):
    COLUMNS = ["#", "Player", "Rule", "Pos", "Old String", "New String", "Δ Score"]

    def __init__(self, parent=None):
        super().__init__(0, len(self.COLUMNS), parent)
        self.setHorizontalHeaderLabels(self.COLUMNS)
        self.horizontalHeader().setSectionResizeMode(4, QHeaderView.Stretch)
        self.horizontalHeader().setSectionResizeMode(5, QHeaderView.Stretch)
        self.setColumnWidth(0, 35)
        self.setColumnWidth(1, 55)
        self.setColumnWidth(2, 90)
        self.setColumnWidth(3, 40)
        self.setColumnWidth(6, 90)
        self.verticalHeader().setVisible(False)
        self.setAlternatingRowColors(True)
        self.setSelectionBehavior(QTableWidget.SelectRows)
        self.setEditTriggers(QTableWidget.NoEditTriggers)
        self.setShowGrid(True)

    def add_entry(self, entry: dict):
        row = self.rowCount()
        self.insertRow(row)

        score_after = entry.get("scores_after", {})
        sc = entry.get("score_change", 0)
        osc = entry.get("opponent_score_change", 0)
        delta = f"+{sc}" if sc > 0 else (f"opp{osc}" if osc < 0 else "—")

        values = [
            str(entry.get("move_number", "")),
            entry.get("player", ""),
            f"{entry.get('pattern','')}->{entry.get('replacement','')}",
            str(entry.get("position", "")),
            entry.get("old_string", ""),
            entry.get("new_string", ""),
            delta,
        ]

        for col, val in enumerate(values):
            item = QTableWidgetItem(val)
            item.setTextAlignment(Qt.AlignCenter)
            if entry.get("player") == "O":
                item.setForeground(Qt.cyan)
            else:
                item.setForeground(Qt.red)
            self.setItem(row, col, item)

        self.scrollToBottom()

    def clear_history(self):
        self.setRowCount(0)


class ScorePanel(QWidget):
    def __init__(self, parent=None):
        super().__init__(parent)
        layout = QGridLayout(self)
        layout.setSpacing(10)

        self.lbl_o_title = QLabel("O Player")
        self.lbl_o_title.setAlignment(Qt.AlignCenter)
        self.lbl_o_title.setStyleSheet("color: #60c0ff; font-size: 14px; font-weight: bold;")

        self.lbl_x_title = QLabel("X Player")
        self.lbl_x_title.setAlignment(Qt.AlignCenter)
        self.lbl_x_title.setStyleSheet("color: #ff8060; font-size: 14px; font-weight: bold;")

        self.lbl_o_score = QLabel("0")
        self.lbl_o_score.setObjectName("labelScoreO")
        self.lbl_o_score.setAlignment(Qt.AlignCenter)
        self.lbl_o_score.setStyleSheet("font-size: 36px; font-weight: bold; color: #60c0ff;")

        self.lbl_x_score = QLabel("0")
        self.lbl_x_score.setObjectName("labelScoreX")
        self.lbl_x_score.setAlignment(Qt.AlignCenter)
        self.lbl_x_score.setStyleSheet("font-size: 36px; font-weight: bold; color: #ff8060;")

        self.lbl_turn = QLabel("Turn: O")
        self.lbl_turn.setObjectName("labelTurn")
        self.lbl_turn.setAlignment(Qt.AlignCenter)

        self.lbl_move_num = QLabel("Move: 0")
        self.lbl_move_num.setAlignment(Qt.AlignCenter)
        self.lbl_move_num.setStyleSheet("color: #8080a8; font-size: 12px;")

        layout.addWidget(self.lbl_o_title, 0, 0)
        layout.addWidget(self.lbl_x_title, 0, 1)
        layout.addWidget(self.lbl_o_score, 1, 0)
        layout.addWidget(self.lbl_x_score, 1, 1)
        layout.addWidget(self.lbl_turn, 2, 0, 1, 2)
        layout.addWidget(self.lbl_move_num, 3, 0, 1, 2)

    def update_state(self, state: GameState):
        self.lbl_o_score.setText(str(state.scores["O"]))
        self.lbl_x_score.setText(str(state.scores["X"]))
        turn_text = f"Current Turn: {'O (Circles)' if state.current_player == 'O' else 'X (Crosses)'}"
        self.lbl_turn.setText(turn_text)
        self.lbl_move_num.setText(f"Move: {state.move_number}")

        if state.current_player == "O":
            self.lbl_turn.setStyleSheet("color: #60c0ff; font-size: 15px; font-weight: bold;")
        else:
            self.lbl_turn.setStyleSheet("color: #ff8060; font-size: 15px; font-weight: bold;")


class AIStatsPanel(QWidget):
    def __init__(self, parent=None):
        super().__init__(parent)
        layout = QGridLayout(self)
        layout.setSpacing(8)

        def make_stat_row(label_text, row):
            lbl = QLabel(label_text + ":")
            lbl.setStyleSheet("color: #8080a8; font-size: 12px;")
            val = QLabel("—")
            val.setStyleSheet("color: #c0c0ff; font-size: 12px; font-weight: bold;")
            layout.addWidget(lbl, row, 0)
            layout.addWidget(val, row, 1)
            return val

        self.val_algorithm = make_stat_row("Algorithm", 0)
        self.val_nodes = make_stat_row("Nodes Explored", 1)
        self.val_pruned = make_stat_row("Pruned Branches", 2)
        self.val_score = make_stat_row("Eval Score", 3)
        self.val_time = make_stat_row("Time (ms)", 4)
        self.val_depth = make_stat_row("Max Depth", 5)

        self.lbl_pv = QLabel("Principal Variation:")
        self.lbl_pv.setStyleSheet("color: #8080a8; font-size: 11px;")
        self.val_pv = QLabel("—")
        self.val_pv.setStyleSheet("color: #9090c0; font-size: 10px;")
        self.val_pv.setWordWrap(True)
        layout.addWidget(self.lbl_pv, 6, 0, 1, 2)
        layout.addWidget(self.val_pv, 7, 0, 1, 2)

    def update_stats(self, stats):
        self.val_algorithm.setText(stats.algorithm or "—")
        self.val_nodes.setText(f"{stats.nodes_explored:,}")
        pruned = stats.pruned_branches
        self.val_pruned.setText(str(pruned) if pruned >= 0 else "N/A")
        self.val_score.setText(f"{stats.evaluation_score:.1f}")
        self.val_time.setText(f"{stats.computation_time * 1000:.1f}")
        self.val_depth.setText(str(stats.max_depth_reached))

        pv_text = " → ".join(m.describe() for m in stats.principal_variation[:5])
        self.val_pv.setText(pv_text if pv_text else "—")

    def clear(self):
        for val in [self.val_algorithm, self.val_nodes, self.val_pruned,
                    self.val_score, self.val_time, self.val_depth, self.val_pv]:
            val.setText("—")


class LogWidget(QTextEdit):
    def __init__(self, parent=None):
        super().__init__(parent)
        self.setReadOnly(True)
        self.setMinimumHeight(80)
        self.setSizePolicy(QSizePolicy.Expanding, QSizePolicy.Expanding)

    def log(self, msg: str, level: str = "INFO"):
        colors = {"INFO": "#8080c0", "WARN": "#c0a030", "ERROR": "#c04040", "AI": "#60a080"}
        color = colors.get(level, "#8080c0")
        self.append(f'<span style="color:{color}">[{level}] {msg}</span>')
        self.verticalScrollBar().setValue(self.verticalScrollBar().maximum())