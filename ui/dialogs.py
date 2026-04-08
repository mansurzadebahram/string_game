from PySide6.QtWidgets import (
    QDialog, QVBoxLayout, QHBoxLayout, QLabel, QPushButton,
    QFrame
)
from PySide6.QtCore import Qt
from PySide6.QtGui import QFont


class GameOverDialog(QDialog):
    def __init__(self, winner, scores, parent=None):
        super().__init__(parent)
        self.setWindowTitle("Game Over")
        self.setModal(True)
        self.setMinimumWidth(320)
        self.setStyleSheet("""
            QDialog { background-color: #1a1a2e; }
            QLabel { color: #c0c0e8; }
            QPushButton {
                background-color: #16213e; color: #c0c0e8;
                border: 1px solid #4040a0; border-radius: 6px;
                padding: 8px 24px; font-size: 13px; font-weight: bold;
            }
            QPushButton:hover { background-color: #0f3460; }
        """)
        layout = QVBoxLayout(self)
        layout.setSpacing(16)
        layout.setContentsMargins(24, 24, 24, 24)

        title = QLabel("🏁 Game Over")
        title.setAlignment(Qt.AlignCenter)
        title.setStyleSheet("font-size: 22px; font-weight: bold; color: #9090f0;")
        layout.addWidget(title)

        if winner:
            symbol = "⭕" if winner == "O" else "❌"
            name = "Circles (O)" if winner == "O" else "Crosses (X)"
            color = "#60c0ff" if winner == "O" else "#ff8060"
            winner_lbl = QLabel(f"{symbol} {name} Wins!")
            winner_lbl.setAlignment(Qt.AlignCenter)
            winner_lbl.setStyleSheet(f"font-size: 18px; font-weight: bold; color: {color}; padding: 8px;")
        else:
            winner_lbl = QLabel("🤝 It's a Draw!")
            winner_lbl.setAlignment(Qt.AlignCenter)
            winner_lbl.setStyleSheet("font-size: 18px; font-weight: bold; color: #c0c060; padding: 8px;")
        layout.addWidget(winner_lbl)

        sep = QFrame()
        sep.setFrameShape(QFrame.HLine)
        sep.setStyleSheet("color: #3d3d6b;")
        layout.addWidget(sep)

        score_lbl = QLabel(f"Final Score   O: {scores['O']}   X: {scores['X']}")
        score_lbl.setAlignment(Qt.AlignCenter)
        score_lbl.setStyleSheet("font-size: 14px; color: #a0a0c8;")
        layout.addWidget(score_lbl)

        btn_layout = QHBoxLayout()
        self.btn_new = QPushButton("New Game")
        self.btn_new.setStyleSheet("""
            background-color: #1a4a2a; color: #80e0a0;
            border: 1px solid #40a060; border-radius: 6px;
            padding: 8px 20px; font-weight: bold;
        """)
        self.btn_close = QPushButton("Close")
        btn_layout.addWidget(self.btn_new)
        btn_layout.addWidget(self.btn_close)
        layout.addLayout(btn_layout)

        self.btn_new.clicked.connect(self.accept)
        self.btn_close.clicked.connect(self.reject)
