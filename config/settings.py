import os
import sys

if getattr(sys, "frozen", False):
    BASE_DIR = sys._MEIPASS
else:
    BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

UI_PATH = os.path.join(BASE_DIR, "ui", "layout.ui")

CELL_SIZE = 28
MAX_TIMER = 999

DIFFICULTIES = {
    "beginner": (8, 8, 10),
    "intermediate": (16, 16, 40),
    "expert": (16, 30, 99),
}

CUSTOM_LIMITS = {
    "min_rows": 8,
    "max_rows": 24,
    "min_cols": 8,
    "max_cols": 30,
    "min_mines": 1,
    "max_mines": 240,
}

NUMBER_COLORS = {
    1: "#0000FF",
    2: "#008000",
    3: "#FF0000",
    4: "#000080",
    5: "#800000",
    6: "#008080",
    7: "#000000",
    8: "#808080",
}

SYMBOLS = {
    "mine": "💣",
    "flag": "🚩",
    "question": "?",
    "face_normal": "🙂",
    "face_click": "😮",
    "face_win": "😎",
    "face_lose": "😵",
}

CELL_CLOSED_STYLE = """
QPushButton {
    background-color: #C0C0C0;
    border-top: 3px solid #FFFFFF;
    border-left: 3px solid #FFFFFF;
    border-right: 3px solid #808080;
    border-bottom: 3px solid #808080;
}
QPushButton:pressed {
    border: 1px solid #808080;
}
"""

def get_cell_open_style(number: int = 0, exploded: bool = False) -> str:
    bg = "#FF0000" if exploded else "#C0C0C0"
    color = NUMBER_COLORS.get(number, "#000000")
    return f"""
    QPushButton {{
        background-color: {bg};
        color: {color};
        border: 1px solid #808080;
    }}
    """
