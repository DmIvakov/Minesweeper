import sys
from PyQt5 import uic
from PyQt5.QtWidgets import QApplication, QMainWindow

from config.settings import UI_PATH, DIFFICULTIES, SYMBOLS
from src.widgets import CellButton


class TestWindow(QMainWindow):
    def __init__(self):
        super().__init__()
        uic.loadUi(UI_PATH, self)

        self.rows, self.cols, self.mines = DIFFICULTIES["beginner"]
        self.buttons = []

        self.smiley_btn.clicked.connect(self.reset_test)
        self.build_grid()
        self.adjustSize()
        self.setFixedSize(self.sizeHint())

    def build_grid(self) -> None:
        for r in range(self.rows):
            row_btns = []
            for c in range(self.cols):
                btn = CellButton(r, c)
                btn.left_pressed.connect(lambda: self.smiley_btn.setText(SYMBOLS["face_click"]))
                btn.left_clicked.connect(self.test_open)
                btn.right_clicked.connect(self.test_flag)
                self.grid_layout.addWidget(btn, r, c)
                row_btns.append(btn)
            self.buttons.append(row_btns)

    def test_open(self, r: int, c: int) -> None:
        self.smiley_btn.setText(SYMBOLS["face_normal"])
        self.buttons[r][c].set_open(number=(r + c) % 4 + 1)

    def test_flag(self, r: int, c: int) -> None:
        btn = self.buttons[r][c]
        btn.set_mark(None if btn.text() == SYMBOLS["flag"] else "flag")

    def reset_test(self) -> None:
        self.smiley_btn.setText(SYMBOLS["face_normal"])
        for row in self.buttons:
            for btn in row:
                btn.set_closed()


if __name__ == "__main__":
    app = QApplication(sys.argv)
    win = TestWindow()
    win.show()
    sys.exit(app.exec_())
