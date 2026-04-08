DARK_THEME = """
QMainWindow, QDialog {
    background-color: #1a1a2e;
    color: #e0e0e0;
}

QWidget {
    background-color: #1a1a2e;
    color: #e0e0e0;
    font-family: 'Segoe UI', Arial, sans-serif;
    font-size: 13px;
}

QGroupBox {
    border: 1px solid #3d3d6b;
    border-radius: 10px;
    margin-top: 12px;
    padding: 12px 8px 8px 8px;
    font-weight: bold;
    font-size: 12px;
    color: #a0a0d0;
}

QGroupBox::title {
    subcontrol-origin: margin;
    subcontrol-position: top left;
    padding: 0 8px;
    color: #7878c0;
}

QPushButton {
    background-color: #1e2a4a;
    color: #c0c0e8;
    border: 1px solid #4040a0;
    border-radius: 8px;
    padding: 7px 14px;
    font-size: 12px;
    font-weight: bold;
    min-height: 30px;
}

QPushButton:hover {
    background-color: #0f3460;
    border-color: #6060c8;
    color: #ffffff;
}

QPushButton:pressed {
    background-color: #0a2040;
    border-color: #8080e8;
}

QPushButton:disabled {
    background-color: #1a1a2e;
    color: #404060;
    border-color: #2a2a4a;
}

QPushButton#btnNewGame {
    background-color: #1a4a2a;
    border-color: #40a060;
    color: #80e0a0;
    font-size: 13px;
    padding: 9px 18px;
    border-radius: 8px;
    min-height: 34px;
}

QPushButton#btnNewGame:hover {
    background-color: #1e5a34;
    border-color: #60c080;
}

QPushButton#btnAiMove {
    background-color: #2a2a5a;
    border-color: #6060c0;
    color: #a0a0ff;
    border-radius: 8px;
}

QPushButton#btnAiMove:hover {
    background-color: #3a3a7a;
    border-color: #8080d8;
}

QPushButton#btnUndo {
    background-color: #3a1a1a;
    border-color: #a04040;
    color: #e08080;
    border-radius: 8px;
}

QPushButton#btnUndo:hover {
    background-color: #4a2a2a;
    border-color: #c06060;
}

/* ── SpinBox: modern pill-style stacked +/- buttons ── */
QSpinBox {
    background-color: #16213e;
    color: #c0c0e8;
    border: 1px solid #4040a0;
    border-radius: 8px;
    padding: 4px 6px 4px 10px;
    padding-right: 52px;
    min-height: 32px;
    font-size: 13px;
    font-weight: bold;
    selection-background-color: #3a3a7a;
}

QSpinBox:hover {
    border-color: #6060c8;
    background-color: #1a2848;
}

QSpinBox:focus {
    border-color: #7070d8;
    background-color: #1c2c50;
}

QSpinBox::up-button {
    subcontrol-origin: border;
    subcontrol-position: center right;
    width: 24px;
    height: 16px;
    margin: 2px 4px 1px 0px;
    background-color: #252f55;
    border: 1px solid #4848a8;
    border-radius: 5px 5px 2px 2px;
}

QSpinBox::up-button:hover {
    background-color: #3040a0;
    border-color: #7070d0;
}

QSpinBox::up-button:pressed {
    background-color: #1a2870;
}

QSpinBox::down-button {
    subcontrol-origin: border;
    subcontrol-position: center right;
    width: 24px;
    height: 16px;
    margin: 1px 4px 2px 0px;
    background-color: #252f55;
    border: 1px solid #4848a8;
    border-radius: 2px 2px 5px 5px;
}

QSpinBox::down-button:hover {
    background-color: #3040a0;
    border-color: #7070d0;
}

QSpinBox::down-button:pressed {
    background-color: #1a2870;
}

QSpinBox::up-arrow {
    image: none;
    width: 0px;
    height: 0px;
    border-left: 4px solid transparent;
    border-right: 4px solid transparent;
    border-bottom: 5px solid #8888e0;
}

QSpinBox::up-arrow:hover {
    border-bottom-color: #b0b0ff;
}

QSpinBox::up-arrow:disabled,
QSpinBox::up-arrow:off {
    border-bottom-color: #2e2e58;
}

QSpinBox::down-arrow {
    image: none;
    width: 0px;
    height: 0px;
    border-left: 4px solid transparent;
    border-right: 4px solid transparent;
    border-top: 5px solid #8888e0;
}

QSpinBox::down-arrow:hover {
    border-top-color: #b0b0ff;
}

QSpinBox::down-arrow:disabled,
QSpinBox::down-arrow:off {
    border-top-color: #2e2e58;
}

/* ── ComboBox ── */
QComboBox {
    background-color: #16213e;
    color: #c0c0e8;
    border: 1px solid #4040a0;
    border-radius: 8px;
    padding: 4px 10px;
    padding-right: 28px;
    min-height: 32px;
    font-size: 13px;
}

QComboBox:hover {
    border-color: #6060c8;
    background-color: #1a2848;
}

QComboBox::drop-down {
    subcontrol-origin: border;
    subcontrol-position: center right;
    border: none;
    width: 26px;
    border-top-right-radius: 8px;
    border-bottom-right-radius: 8px;
    background-color: transparent;
}

QComboBox::down-arrow {
    width: 0;
    height: 0;
    border-left: 5px solid transparent;
    border-right: 5px solid transparent;
    border-top: 6px solid #7070c8;
    margin-right: 8px;
}

QComboBox QAbstractItemView {
    background-color: #16213e;
    color: #c0c0e8;
    border: 1px solid #4040a0;
    border-radius: 6px;
    selection-background-color: #2a2a6a;
    padding: 2px;
}

QTableWidget {
    background-color: #12122a;
    color: #d0d0e8;
    border: 1px solid #3d3d6b;
    border-radius: 6px;
    gridline-color: #2a2a4a;
    alternate-background-color: #16162e;
    font-size: 12px;
}

QTableWidget::item {
    padding: 4px 6px;
}

QTableWidget::item:selected {
    background-color: #2a2a6a;
    color: #ffffff;
}

QHeaderView::section {
    background-color: #1a1a40;
    color: #8080c8;
    border: none;
    border-bottom: 1px solid #3d3d6b;
    padding: 5px 6px;
    font-weight: bold;
    font-size: 11px;
}

QLabel {
    color: #c0c0e8;
    background: transparent;
}

QLabel#labelTitle {
    font-size: 20px;
    font-weight: bold;
    color: #9090f0;
    letter-spacing: 2px;
}

QLabel#labelScore {
    font-size: 26px;
    font-weight: bold;
}

QLabel#labelScoreO {
    color: #60c0ff;
}

QLabel#labelScoreX {
    color: #ff8060;
}

QLabel#labelTurn {
    font-size: 13px;
    color: #b0b0e8;
    font-weight: bold;
}

QLabel#labelWinner {
    font-size: 16px;
    font-weight: bold;
    color: #80ff80;
    padding: 8px;
    border: 2px solid #40a040;
    border-radius: 8px;
    background-color: #0a2a0a;
}

QScrollArea {
    border: none;
    background: transparent;
}

QScrollBar:vertical {
    background-color: #12122a;
    width: 8px;
    border-radius: 4px;
    margin: 2px;
}

QScrollBar::handle:vertical {
    background-color: #3a3a7a;
    border-radius: 4px;
    min-height: 24px;
}

QScrollBar::handle:vertical:hover {
    background-color: #5a5aaa;
}

QScrollBar::add-line:vertical, QScrollBar::sub-line:vertical {
    height: 0px;
}

QScrollBar:horizontal {
    background-color: #12122a;
    height: 8px;
    border-radius: 4px;
    margin: 2px;
}

QScrollBar::handle:horizontal {
    background-color: #3a3a7a;
    border-radius: 4px;
    min-width: 24px;
}

QScrollBar::handle:horizontal:hover {
    background-color: #5a5aaa;
}

QScrollBar::add-line:horizontal, QScrollBar::sub-line:horizontal {
    width: 0px;
}

QTextEdit {
    background-color: #12122a;
    color: #a0a0c8;
    border: 1px solid #2a2a4a;
    border-radius: 6px;
    font-family: 'Consolas', 'Courier New', monospace;
    font-size: 11px;
    padding: 4px;
}

QStatusBar {
    background-color: #12122a;
    color: #6060a0;
    border-top: 1px solid #2a2a4a;
    font-size: 11px;
    padding: 2px 6px;
}

QSplitter::handle {
    background-color: #2a2a4a;
}

QTabWidget::pane {
    border: 1px solid #3d3d6b;
    border-radius: 6px;
    background-color: #16162e;
}

QTabBar::tab {
    background-color: #12122a;
    color: #7070a8;
    border: 1px solid #2a2a4a;
    padding: 5px 12px;
    margin-right: 2px;
    border-top-left-radius: 6px;
    border-top-right-radius: 6px;
    font-size: 12px;
}

QTabBar::tab:selected {
    background-color: #1e1e4a;
    color: #a0a0e8;
    border-bottom-color: #1e1e4a;
}

QTabBar::tab:hover {
    background-color: #1a1a3e;
    color: #9090d8;
}

QRadioButton {
    color: #c0c0e8;
    spacing: 6px;
    font-size: 12px;
}

QRadioButton::indicator {
    width: 14px;
    height: 14px;
    border: 2px solid #4040a0;
    border-radius: 7px;
    background-color: #12122a;
}

QRadioButton::indicator:checked {
    background-color: #6060c8;
    border-color: #8080e8;
}

QFrame#separator {
    color: #3d3d6b;
}
"""

SYMBOL_O_STYLE = """
    background-color: #0a2a4a;
    color: #60c0ff;
    border: 2px solid #3080c0;
    border-radius: 8px;
    font-size: 20px;
    font-weight: bold;
    min-width: 36px;
    min-height: 36px;
    max-width: 36px;
    max-height: 36px;
"""

SYMBOL_X_STYLE = """
    background-color: #3a1a0a;
    color: #ff8060;
    border: 2px solid #c06030;
    border-radius: 8px;
    font-size: 20px;
    font-weight: bold;
    min-width: 36px;
    min-height: 36px;
    max-width: 36px;
    max-height: 36px;
"""

SYMBOL_O_HIGHLIGHT_STYLE = """
    background-color: #103a6a;
    color: #80e0ff;
    border: 3px solid #60b0ff;
    border-radius: 8px;
    font-size: 20px;
    font-weight: bold;
    min-width: 36px;
    min-height: 36px;
    max-width: 36px;
    max-height: 36px;
"""

SYMBOL_X_HIGHLIGHT_STYLE = """
    background-color: #5a2a1a;
    color: #ffa080;
    border: 3px solid #ff7040;
    border-radius: 8px;
    font-size: 20px;
    font-weight: bold;
    min-width: 36px;
    min-height: 36px;
    max-width: 36px;
    max-height: 36px;
"""

MOVE_BUTTON_O_STYLE = """
    background-color: #0d3a5a;
    color: #70d0ff;
    border: 1px solid #3090d0;
    border-radius: 10px;
    font-size: 12px;
    font-weight: bold;
    padding: 6px 14px;
    min-height: 32px;
    text-align: center;
"""

MOVE_BUTTON_X_STYLE = """
    background-color: #4a2010;
    color: #ffaa80;
    border: 1px solid #c05020;
    border-radius: 10px;
    font-size: 12px;
    font-weight: bold;
    padding: 6px 14px;
    min-height: 32px;
    text-align: center;
"""

ARROW_SPIN_BTN_STYLE = """
    QPushButton {
        background-color: #1e2a4a;
        color: #9090e8;
        border: 1px solid #4040a0;
        border-radius: 8px;
        font-size: 18px;
        font-weight: bold;
        padding: 0px;
    }
    QPushButton:hover {
        background-color: #2a3a6a;
        border-color: #6060c8;
        color: #c0c0ff;
    }
    QPushButton:pressed {
        background-color: #0f2050;
        border-color: #8080e8;
    }
    QPushButton:disabled {
        background-color: #141422;
        color: #303050;
        border-color: #252540;
    }
"""

ARROW_SPIN_LABEL_STYLE = """
    color: #c0c0e8;
    background-color: #12122a;
    border: 1px solid #3a3a7a;
    border-radius: 6px;
    font-size: 14px;
    font-weight: bold;
    padding: 4px 6px;
"""

# Appended styles for Export / Load buttons
DARK_THEME = DARK_THEME[:-3] + """
QPushButton#btnExport {
    background-color: #1a3a2a;
    border-color: #40806a;
    color: #70c8a8;
    border-radius: 8px;
}

QPushButton#btnExport:hover {
    background-color: #1e4a34;
    border-color: #60a888;
}

QPushButton#btnExport:disabled {
    background-color: #1a1a2e;
    color: #304840;
    border-color: #2a2a4a;
}

QPushButton#btnLoad {
    background-color: #2a2a1a;
    border-color: #806840;
    color: #c8a870;
    border-radius: 8px;
}

QPushButton#btnLoad:hover {
    background-color: #3a3a1e;
    border-color: #a08850;
}
"""