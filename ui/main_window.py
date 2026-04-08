from PySide6.QtWidgets import (
    QMainWindow, QWidget, QVBoxLayout, QHBoxLayout,
    QLabel, QPushButton, QComboBox, QGroupBox,
    QSplitter, QScrollArea, QTabWidget, QRadioButton,
    QButtonGroup, QFrame, QSizePolicy, QStatusBar, QApplication,
    QFileDialog, QMessageBox
)
from PySide6.QtCore import Qt, QThread, Signal, QObject, QTimer
from PySide6.QtGui import QFont, QIcon, QPixmap, QPainter, QColor, QPen, QBrush

from ui.widgets import (
    StringDisplayWidget, MoveListWidget, HistoryTableWidget,
    ScorePanel, AIStatsPanel, LogWidget, ArrowSpinBox
)
from ui.dialogs import GameOverDialog
from ui.styles import DARK_THEME

from game.state import GameState
from game.engine import GameEngine
from game.rules import generate_initial_string, get_legal_moves
from game.move import Move

from game.exporter import export_game, save_to_file, load_from_file, validate_record
from ai.minimax import MinimaxAI
from ai.alphabeta import AlphaBetaAI
from ai.stats import SearchStats

from typing import Optional


class AIWorker(QObject):
    finished = Signal(object, object)
    error = Signal(str)

    def __init__(self, ai, state):
        super().__init__()
        self._ai = ai
        self._state = state

    def run(self):
        try:
            move, score = self._ai.search(self._state)
            self.finished.emit(move, self._ai.get_stats())
        except Exception as e:
            self.error.emit(str(e))


class MainWindow(QMainWindow):
    def __init__(self):
        super().__init__()
        self._engine = GameEngine()
        self._state: Optional[GameState] = None
        self._human_player: str = "O"
        self._ai_player: str = "X"
        self._ai_algorithm: str = "Alpha-Beta"
        self._ai_depth: int = 4
        self._ai_thread: Optional[QThread] = None
        self._game_started: bool = False

        self.setWindowTitle("String Reduction Game — Minimax & Alpha-Beta")
        self.setMinimumSize(800, 560)
        self.resize(1280, 800)
        self.setStyleSheet(DARK_THEME)

        self._build_ui()
        self._connect_signals()
        self.setWindowIcon(self._make_icon())
        self._update_status("Welcome! Configure game settings and click New Game.")

    def _make_icon(self) -> QIcon:
        px = QPixmap(64, 64)
        px.fill(Qt.transparent)
        p = QPainter(px)
        p.setRenderHint(QPainter.Antialiasing)
        # Dark background circle
        p.setBrush(QBrush(QColor("#1a1a2e")))
        p.setPen(QPen(QColor("#4040a0"), 3))
        p.drawEllipse(2, 2, 60, 60)
        # O symbol — left half, cyan
        p.setPen(QPen(QColor("#60c0ff"), 5))
        p.setBrush(Qt.NoBrush)
        p.drawEllipse(8, 14, 22, 22)
        # X symbol — right half, orange-red
        pen_x = QPen(QColor("#ff8060"), 5)
        pen_x.setCapStyle(Qt.RoundCap)
        p.setPen(pen_x)
        p.drawLine(36, 14, 56, 36)
        p.drawLine(56, 14, 36, 36)
        p.end()
        return QIcon(px)

    def _build_ui(self):
        central = QWidget()
        self.setCentralWidget(central)
        root_layout = QHBoxLayout(central)
        root_layout.setSpacing(8)
        root_layout.setContentsMargins(8, 8, 8, 8)

        left_panel = self._build_left_panel()
        right_panel = self._build_right_panel()

        splitter = QSplitter(Qt.Horizontal)
        splitter.addWidget(left_panel)
        splitter.addWidget(right_panel)
        splitter.setStretchFactor(0, 0)
        splitter.setStretchFactor(1, 1)
        splitter.setSizes([300, 900])
        splitter.setHandleWidth(4)

        root_layout.addWidget(splitter)

        self.statusBar().showMessage("Ready")

    def _build_left_panel(self) -> QWidget:
        panel = QWidget()
        panel.setMinimumWidth(260)
        panel.setMaximumWidth(400)
        layout = QVBoxLayout(panel)
        layout.setSpacing(10)

        title = QLabel("STRING GAME")
        title.setObjectName("labelTitle")
        title.setAlignment(Qt.AlignCenter)
        layout.addWidget(title)

        layout.addWidget(self._build_setup_group())
        layout.addWidget(self._build_controls_group())
        layout.addWidget(self._build_score_group())
        layout.addStretch()
        return panel

    def _build_setup_group(self) -> QGroupBox:
        group = QGroupBox("Game Setup")
        layout = QVBoxLayout(group)
        layout.setSpacing(8)

        row1 = QHBoxLayout()
        row1.addWidget(QLabel("String length:"))
        row1.addStretch()
        self.spin_length = ArrowSpinBox(minimum=15, maximum=25, value=18)
        row1.addWidget(self.spin_length)
        layout.addLayout(row1)

        layout.addWidget(QLabel("You play as:"))
        bg = QButtonGroup(self)
        radio_row = QHBoxLayout()
        self.radio_o = QRadioButton("⭕ Circles (O) — goes first")
        self.radio_x = QRadioButton("❌ Crosses (X)")
        self.radio_o.setChecked(True)
        bg.addButton(self.radio_o)
        bg.addButton(self.radio_x)
        radio_row.addWidget(self.radio_o)
        radio_row.addWidget(self.radio_x)
        layout.addLayout(radio_row)

        row2 = QHBoxLayout()
        row2.addWidget(QLabel("AI Algorithm:"))
        self.combo_algo = QComboBox()
        self.combo_algo.addItems(["Alpha-Beta Pruning", "Minimax"])
        row2.addWidget(self.combo_algo)
        layout.addLayout(row2)

        row3 = QHBoxLayout()
        row3.addWidget(QLabel("Search depth:"))
        row3.addStretch()
        self.spin_depth = ArrowSpinBox(minimum=1, maximum=10, value=4)
        row3.addWidget(self.spin_depth)
        layout.addLayout(row3)

        self.btn_new_game = QPushButton("▶  New Game")
        self.btn_new_game.setObjectName("btnNewGame")
        layout.addWidget(self.btn_new_game)

        return group

    def _build_controls_group(self) -> QGroupBox:
        group = QGroupBox("Controls")
        layout = QVBoxLayout(group)
        layout.setSpacing(6)

        self.btn_ai_move = QPushButton("🤖  AI Move")
        self.btn_ai_move.setObjectName("btnAiMove")
        self.btn_ai_move.setEnabled(False)

        self.btn_undo = QPushButton("↩  Undo")
        self.btn_undo.setObjectName("btnUndo")
        self.btn_undo.setEnabled(False)

        self.btn_export = QPushButton("💾  Export JSON")
        self.btn_export.setObjectName("btnExport")
        self.btn_export.setEnabled(False)

        self.btn_load = QPushButton("📂  Load Replay")
        self.btn_load.setObjectName("btnLoad")

        layout.addWidget(self.btn_ai_move)
        layout.addWidget(self.btn_undo)
        layout.addWidget(self.btn_export)
        layout.addWidget(self.btn_load)
        return group

    def _build_score_group(self) -> QGroupBox:
        group = QGroupBox("Score")
        layout = QVBoxLayout(group)
        self.score_panel = ScorePanel()
        layout.addWidget(self.score_panel)
        return group

    def _build_right_panel(self) -> QWidget:
        panel = QWidget()
        layout = QVBoxLayout(panel)
        layout.setSpacing(8)

        layout.addWidget(self._build_string_group())

        tabs = QTabWidget()
        tabs.addTab(self._build_moves_tab(), "Legal Moves")
        tabs.addTab(self._build_history_tab(), "Move History")
        tabs.addTab(self._build_ai_tab(), "AI Analysis")
        tabs.addTab(self._build_log_tab(), "Log")
        layout.addWidget(tabs, stretch=1)

        self.lbl_winner = QLabel("")
        self.lbl_winner.setObjectName("labelWinner")
        self.lbl_winner.setAlignment(Qt.AlignCenter)
        self.lbl_winner.setVisible(False)
        layout.addWidget(self.lbl_winner)

        return panel

    def _build_string_group(self) -> QGroupBox:
        group = QGroupBox("Current String")
        layout = QVBoxLayout(group)

        scroll = QScrollArea()
        scroll.setWidgetResizable(True)
        scroll.setHorizontalScrollBarPolicy(Qt.ScrollBarAsNeeded)
        scroll.setVerticalScrollBarPolicy(Qt.ScrollBarAlwaysOff)
        scroll.setMinimumHeight(56)
        scroll.setMaximumHeight(90)

        self.string_display = StringDisplayWidget()
        scroll.setWidget(self.string_display)
        layout.addWidget(scroll)
        return group

    def _build_moves_tab(self) -> QWidget:
        w = QWidget()
        layout = QVBoxLayout(w)
        self.lbl_moves_header = QLabel("No game in progress")
        self.lbl_moves_header.setStyleSheet("color: #7070a0; font-size: 12px;")
        layout.addWidget(self.lbl_moves_header)

        scroll = QScrollArea()
        scroll.setWidgetResizable(True)
        self.move_list = MoveListWidget()
        scroll.setWidget(self.move_list)
        layout.addWidget(scroll)
        return w

    def _build_history_tab(self) -> QWidget:
        w = QWidget()
        layout = QVBoxLayout(w)
        self.history_table = HistoryTableWidget()
        layout.addWidget(self.history_table)
        return w

    def _build_ai_tab(self) -> QWidget:
        w = QWidget()
        layout = QVBoxLayout(w)
        ai_group = QGroupBox("Last AI Search Statistics")
        ai_layout = QVBoxLayout(ai_group)
        self.ai_stats_panel = AIStatsPanel()
        ai_layout.addWidget(self.ai_stats_panel)
        layout.addWidget(ai_group)
        layout.addStretch()
        return w

    def _build_log_tab(self) -> QWidget:
        w = QWidget()
        layout = QVBoxLayout(w)
        self.log_widget = LogWidget()
        layout.addWidget(self.log_widget)
        return w

    def _connect_signals(self):
        self.btn_new_game.clicked.connect(self._on_new_game)
        self.btn_ai_move.clicked.connect(self._on_ai_move)
        self.btn_undo.clicked.connect(self._on_undo)
        self.btn_export.clicked.connect(self._on_export)
        self.btn_load.clicked.connect(self._on_load)
        self.move_list.move_chosen.connect(self._on_human_move)

    def _on_new_game(self):
        length = self.spin_length.value()
        self._human_player = "O" if self.radio_o.isChecked() else "X"
        self._ai_player = "X" if self._human_player == "O" else "O"
        self._ai_algorithm = "Alpha-Beta" if "Alpha" in self.combo_algo.currentText() else "Minimax"
        self._ai_depth = self.spin_depth.value()

        string = generate_initial_string(length)
        self._state = GameState(string=string)
        self._game_started = True

        self.lbl_winner.setVisible(False)
        self.history_table.clear_history()
        self.ai_stats_panel.clear()
        self.log_widget.clear()
        self.btn_export.setEnabled(False)

        self.log_widget.log(f"New game started. Length={length}, Human={self._human_player}, AI={self._ai_player}, Algo={self._ai_algorithm}, Depth={self._ai_depth}", "INFO")
        self.log_widget.log(f"Initial string: {string}", "INFO")

        self._refresh_ui()
        self._update_status(f"Game started! String length: {length}")

        if self._state.current_player == self._ai_player:
            QTimer.singleShot(300, self._on_ai_move)

    def _on_human_move(self, move: Move):
        if not self._state or self._state.is_over:
            return
        if self._state.current_player != self._human_player:
            return

        self.log_widget.log(f"Human plays: {move.describe()}", "INFO")
        self._state = self._engine.apply_move(self._state, move)
        self._add_history_entry()
        self._refresh_ui()

        if self._state.is_over:
            self._handle_game_over()
        elif self._state.current_player == self._ai_player:
            QTimer.singleShot(200, self._on_ai_move)

    def _on_ai_move(self):
        if not self._state or self._state.is_over:
            return
        if self._state.current_player != self._ai_player:
            return

        self.btn_ai_move.setEnabled(False)
        self.move_list.clear()
        self._update_status("AI is thinking...")

        if self._ai_algorithm == "Alpha-Beta":
            ai = AlphaBetaAI(self._ai_player, self._ai_depth)
        else:
            ai = MinimaxAI(self._ai_player, self._ai_depth)

        self._ai_thread = QThread()
        self._ai_worker = AIWorker(ai, self._state.copy())
        self._ai_worker.moveToThread(self._ai_thread)
        self._ai_thread.started.connect(self._ai_worker.run)
        self._ai_worker.finished.connect(self._on_ai_result)
        self._ai_worker.error.connect(self._on_ai_error)
        self._ai_worker.finished.connect(self._ai_thread.quit)
        self._ai_thread.start()

    def _on_ai_result(self, move: Optional[Move], stats: SearchStats):
        self.ai_stats_panel.update_stats(stats)
        self.log_widget.log(
            f"AI ({stats.algorithm}) explored {stats.nodes_explored} nodes, "
            f"pruned {stats.pruned_branches}, time {stats.computation_time*1000:.1f}ms, "
            f"eval={stats.evaluation_score:.1f}", "AI"
        )

        if move is None:
            self.log_widget.log("AI has no legal moves.", "WARN")
            self._state = self._engine._check_terminal(self._state)
            self._refresh_ui()
            if self._state.is_over:
                self._handle_game_over()
            return

        self.log_widget.log(f"AI plays: {move.describe()}", "AI")
        self._state = self._engine.apply_move(self._state, move)
        self._add_history_entry()
        self._refresh_ui()

        if self._state.is_over:
            self._handle_game_over()

    def _on_ai_error(self, msg: str):
        self.log_widget.log(f"AI error: {msg}", "ERROR")
        self._update_status("AI error occurred.")
        self.btn_ai_move.setEnabled(True)

    def _on_undo(self):
        if not self._state or not self._state.history:
            return
        new_state = self._engine.undo_last_move(self._state)
        if new_state is None:
            return
        if new_state.current_player == self._ai_player and new_state.history:
            new_state = self._engine.undo_last_move(new_state)
        if new_state is None:
            return
        self._state = new_state
        last_row = self.history_table.rowCount()
        if last_row > 0:
            self.history_table.removeRow(last_row - 1)
        if last_row > 1:
            self.history_table.removeRow(last_row - 2)
        self.log_widget.log("Move undone.", "INFO")
        self._refresh_ui()

    def _add_history_entry(self):
        if self._state.history:
            self.history_table.add_entry(self._state.history[-1])
            self.btn_export.setEnabled(True)

    def _handle_game_over(self):
        state = self._state
        winner = state.winner
        scores = state.scores

        if winner:
            name = "Circles (O)" if winner == "O" else "Crosses (X)"
            self.lbl_winner.setText(f"🏆 {name} Wins!  O:{scores['O']}  X:{scores['X']}")
            self.lbl_winner.setStyleSheet(
                f"font-size: 16px; font-weight: bold; padding: 8px; border-radius: 6px; border: 2px solid "
                + ("#3080c0; color: #60c0ff; background-color: #0a1a3a;" if winner == "O" else "#c05030; color: #ff8060; background-color: #2a0a0a;")
            )
        else:
            self.lbl_winner.setText(f"🤝 Draw!  O:{scores['O']}  X:{scores['X']}")
            self.lbl_winner.setStyleSheet(
                "font-size: 16px; font-weight: bold; padding: 8px; border-radius: 6px; border: 2px solid #808040; color: #c0c060; background-color: #1a1a0a;"
            )
        self.lbl_winner.setVisible(True)

        self.btn_ai_move.setEnabled(False)
        self.btn_undo.setEnabled(True)
        self.move_list.clear()

        self._update_status("Game over!")
        self.log_widget.log(f"Game over! Winner: {winner or 'Draw'}. Scores: O={scores['O']}, X={scores['X']}", "INFO")

        QTimer.singleShot(800, lambda: self._show_game_over_dialog(winner, scores))

    def _show_game_over_dialog(self, winner, scores):
        dlg = GameOverDialog(winner, scores, self)
        result = dlg.exec()
        if result == GameOverDialog.Accepted:
            self._on_new_game()

    def _on_export(self):
        if not self._state or not self._state.history:
            return
        filepath, _ = QFileDialog.getSaveFileName(
            self, "Export Game", "string_game_export.json",
            "JSON Files (*.json);;All Files (*)"
        )
        if not filepath:
            return
        try:
            record = export_game(
                self._state,
                human_player=self._human_player,
                ai_player=self._ai_player,
                algorithm=self._ai_algorithm,
                depth=self._ai_depth,
            )
            save_to_file(record, filepath)
            self.log_widget.log(f"Game exported to {filepath}", "INFO")
            self._update_status(f"Exported to {filepath}")
        except Exception as e:
            QMessageBox.critical(self, "Export Failed", str(e))
            self.log_widget.log(f"Export error: {e}", "ERROR")

    def _on_load(self):
        filepath, _ = QFileDialog.getOpenFileName(
            self, "Load Replay", "",
            "JSON Files (*.json);;All Files (*)"
        )
        if not filepath:
            return
        try:
            record = load_from_file(filepath)
            ok, err = validate_record(record)
            if not ok:
                QMessageBox.critical(self, "Invalid File", err)
                return
            self._show_replay(record)
        except Exception as e:
            QMessageBox.critical(self, "Load Failed", str(e))
            self.log_widget.log(f"Load error: {e}", "ERROR")

    def _show_replay(self, record: dict):
        """Populate history table and log from a loaded JSON record."""
        meta = record["meta"]
        game = record["game"]
        moves = record["moves"]

        self.history_table.clear_history()
        self.log_widget.clear()
        self.ai_stats_panel.clear()
        self.move_list.clear()
        self.lbl_winner.setVisible(False)
        self.string_display.clear()

        self.log_widget.log(
            f"Replay loaded — {meta['algorithm']} depth {meta['search_depth']}, "
            f"Human={meta['human_player']}, AI={meta['ai_player']}", "INFO"
        )
        self.log_widget.log(f"Initial string: {game['initial_string']}", "INFO")

        for m in moves:
            sc = m["score_change"]
            osc = m["opponent_score_change"]
            delta = f"+{sc}" if sc > 0 else (f"opp{osc}" if osc < 0 else "—")
            entry = {
                "move_number":           m["move_number"],
                "player":                m["player"],
                "pattern":               m["pattern"],
                "replacement":           m["replacement"],
                "position":              m["position"],
                "old_string":            m["string_before"],
                "new_string":            m["string_after"],
                "score_change":          m["score_change"],
                "opponent_score_change": m["opponent_score_change"],
                "scores_after":          m["scores_after"],
            }
            self.history_table.add_entry(entry)
            self.log_widget.log(
                f"Move {m['move_number']} [{m['player']}] "
                f"{m['pattern']}→{m['replacement']} pos {m['position']} {delta}", "INFO"
            )

        winner = game["winner"]
        scores = game["final_scores"]
        if winner:
            name = "Circles (O)" if winner == "O" else "Crosses (X)"
            self.lbl_winner.setText(f"🏆 {name} Wins!  O:{scores['O']}  X:{scores['X']}")
            self.lbl_winner.setStyleSheet(
                "font-size: 16px; font-weight: bold; padding: 8px; border-radius: 6px; border: 2px solid "
                + ("#3080c0; color: #60c0ff; background-color: #0a1a3a;" if winner == "O"
                   else "#c05030; color: #ff8060; background-color: #2a0a0a;")
            )
        else:
            self.lbl_winner.setText(f"🤝 Draw!  O:{scores['O']}  X:{scores['X']}")
            self.lbl_winner.setStyleSheet(
                "font-size: 16px; font-weight: bold; padding: 8px; border-radius: 6px; "
                "border: 2px solid #808040; color: #c0c060; background-color: #1a1a0a;"
            )
        self.lbl_winner.setVisible(True)

        final_str = game["final_string"]
        self.string_display.update_string(final_str)
        self.score_panel.lbl_o_score.setText(str(scores["O"]))
        self.score_panel.lbl_x_score.setText(str(scores["X"]))
        self.score_panel.lbl_turn.setText("Replay complete")
        self.score_panel.lbl_move_num.setText(f"Move: {game['total_moves']}")

        self.btn_export.setEnabled(False)
        self.btn_undo.setEnabled(False)
        self.btn_ai_move.setEnabled(False)
        self._update_status(f"Replay loaded — {len(moves)} moves, winner: {winner or 'Draw'}")
        self.log_widget.log(
            f"Replay complete. Winner: {winner or 'Draw'}. "
            f"O={scores['O']} X={scores['X']}", "INFO"
        )

    def _refresh_ui(self):
        if not self._state:
            return

        state = self._state
        legal_moves = get_legal_moves(state.string, state.current_player)
        highlight_pos = set()
        for m in legal_moves:
            highlight_pos.add(m.position)
            highlight_pos.add(m.position + 1)

        self.string_display.update_string(state.string, highlight_pos if not state.is_over else set())
        self.score_panel.update_state(state)

        is_human_turn = state.current_player == self._human_player and not state.is_over
        is_ai_turn = state.current_player == self._ai_player and not state.is_over

        if is_human_turn and legal_moves:
            self.move_list.set_moves(legal_moves, state.current_player)
            header = f"{len(legal_moves)} legal move(s) for you ({self._human_player})"
        elif state.is_over:
            self.move_list.clear()
            header = "Game over"
        elif is_ai_turn:
            self.move_list.clear()
            header = f"AI ({self._ai_player}) is thinking..."
        else:
            self.move_list.clear()
            header = "No legal moves"

        self.lbl_moves_header.setText(header)
        self.btn_ai_move.setEnabled(is_ai_turn and bool(legal_moves))
        self.btn_undo.setEnabled(bool(state.history) and not state.is_over)

        if state.is_over:
            self._update_status(f"Game over. Winner: {state.winner or 'Draw'}")
        elif is_human_turn:
            self._update_status(f"Your turn ({self._human_player}) — {len(legal_moves)} moves available")
        else:
            self._update_status(f"AI's turn ({self._ai_player}) — {self._ai_algorithm}")

    def _update_status(self, msg: str):
        self.statusBar().showMessage(msg)