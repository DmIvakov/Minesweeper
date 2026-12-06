from PyQt5.QtWidgets import (
    QPushButton, QDialog, QFormLayout, QSpinBox, QDialogButtonBox
)
from PyQt5.QtCore import Qt, pyqtSignal
from PyQt5.QtGui import QFont

from config.settings import (
    CELL_SIZE, CUSTOM_LIMITS, SYMBOLS,
    CELL_CLOSED_STYLE, get_cell_open_style
)


class CellButton(QPushButton):
    left_pressed = pyqtSignal()
    right_pressed = pyqtSignal()         
    left_clicked = pyqtSignal(int, int) 
    right_clicked = pyqtSignal(int, int)   

    def __init__(self, row: int, col: int):
        super().__init__()
        self.row = row
        self.col = col
        self.setFixedSize(CELL_SIZE, CELL_SIZE)
        self.setFont(QFont("Arial", 12, QFont.Bold))
        self.set_closed()

    def mousePressEvent(self, event) -> None:
        if event.button() == Qt.LeftButton and self.isEnabled():
            self.left_pressed.emit()
        elif event.button() == Qt.RightButton and self.isEnabled():
            self.right_pressed.emit()

    def mouseReleaseEvent(self, event) -> None:
        if not self.isEnabled():
            return
        
        is_inside = self.rect().contains(event.pos())

        if event.button() == Qt.LeftButton and is_inside:
            self.left_clicked.emit(self.row, self.col)
        elif event.button() == Qt.RightButton and is_inside:
            self.right_clicked.emit(self.row, self.col) 


    def set_closed(self) -> None:
        self.setText("")
        self.setEnabled(True)
        self.setStyleSheet(CELL_CLOSED_STYLE)

    def set_mark(self, mark_type: str | None) -> None:
        if self.isEnabled():
            self.setText(SYMBOLS.get(mark_type, ""))

    def set_open(self, number: int = 0, is_mine: bool = False, exploded: bool = False) -> None:
        self.setEnabled(False)
        if is_mine:
            self.setText(SYMBOLS["mine"])
        elif number > 0:
            self.setText(str(number))
        else:
            self.setText("")
        self.setStyleSheet(get_cell_open_style(number=number, exploded=exploded))


class CustomBoardDialog(QDialog):
    def __init__(self, rows: int, cols: int, mines: int, parent=None):
        super().__init__(parent)
        self.setWindowTitle("Plansza użytkownika")
        layout = QFormLayout(self)

        self.rows_spin = QSpinBox()
        self.rows_spin.setRange(CUSTOM_LIMITS["min_rows"], CUSTOM_LIMITS["max_rows"])
        self.rows_spin.setValue(rows)

        self.cols_spin = QSpinBox()
        self.cols_spin.setRange(CUSTOM_LIMITS["min_cols"], CUSTOM_LIMITS["max_cols"])
        self.cols_spin.setValue(cols)

        self.mines_spin = QSpinBox()
        self.mines_spin.setRange(CUSTOM_LIMITS["min_mines"], CUSTOM_LIMITS["max_mines"])
        self.mines_spin.setValue(mines)

        layout.addRow(f"Wysokość ({CUSTOM_LIMITS['min_rows']}–{CUSTOM_LIMITS['max_rows']}):", self.rows_spin)
        layout.addRow(f"Szerokość ({CUSTOM_LIMITS['min_cols']}–{CUSTOM_LIMITS['max_cols']}):", self.cols_spin)
        layout.addRow("Liczba min:", self.mines_spin)

        buttons = QDialogButtonBox(QDialogButtonBox.Ok | QDialogButtonBox.Cancel)
        buttons.accepted.connect(self.accept)
        buttons.rejected.connect(self.reject)
        layout.addRow(buttons)

    def get_values(self) -> tuple[int, int, int]:
        r = self.rows_spin.value()
        c = self.cols_spin.value()
        max_mines = (r * c) // 3
        m = min(self.mines_spin.value(), max_mines)
        return r, c, m
    