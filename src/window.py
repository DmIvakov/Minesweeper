from PyQt5 import uic
from PyQt5.QtWidgets import QMainWindow, QDialog, QMessageBox
from PyQt5.QtCore import QTimer

from config.settings import UI_PATH, DIFFICULTIES, SYMBOLS, MAX_TIMER
from src.board import MinesweeperBoard
from src.widgets import CellButton, CustomBoardDialog

class MinesweeperWindow(QMainWindow):
    def __init__(self):
        super().__init__()
        uic.loadUi(UI_PATH, self)

        self.rows, self.cols, self.mines_count = DIFFICULTIES["beginner"]
        self.buttons: list[list[CellButton]] = []
        self.board: MinesweeperBoard | None = None
        self.elapsed_seconds: int = 0

        self.timer = QTimer(self)
        self.timer.setInterval(1000)
        self.timer.timeout.connect(self._on_tick)

        self._connect_menu()
        self.smiley_btn.clicked.connect(self.start_new_game)

        self.start_new_game()

    def _connect_menu(self) -> None:
        self.action_new_game.triggered.connect(self.start_new_game)
        self.action_beginner.triggered.connect(
            lambda: self.change_difficulty(*DIFFICULTIES["beginner"])
        )
        self.action_intermediate.triggered.connect(
            lambda: self.change_difficulty(*DIFFICULTIES["intermediate"])
        )
        self.action_expert.triggered.connect(
            lambda: self.change_difficulty(*DIFFICULTIES["expert"])
        )
        self.action_custom.triggered.connect(self._open_custom_dialog)
        self.action_exit.triggered.connect(self.close)
        self.action_rules.triggered.connect(self._show_rules)

    def change_difficulty(self, rows: int, cols: int, mines: int) -> None:
        self.rows = rows
        self.cols = cols
        self.mines_count = mines
        self.start_new_game()

    def start_new_game(self) -> None:
        self.timer.stop()
        self.elapsed_seconds = 0
        self.board = MinesweeperBoard(self.rows, self.cols, self.mines_count)

        self._update_timer_display()
        self._update_mines_display()
        self.smiley_btn.setText(SYMBOLS["face_normal"])

        self._rebuild_grid()
        self.adjustSize()
        self.setFixedSize(self.sizeHint())

    def _rebuild_grid(self) -> None:
        while self.grid_layout.count():
            item = self.grid_layout.takeAt(0)
            if item.widget():
                item.widget().deleteLater()
        self.buttons.clear()

        for r in range(self.rows):
            row_btns = []
            for c in range(self.cols):
                btn = CellButton(r, c)
                btn.left_pressed.connect(self._on_button_pressed)
                btn.right_pressed.connect(self._on_button_pressed)
                btn.left_clicked.connect(self._on_left_click)
                btn.right_clicked.connect(self._on_right_click)
                self.grid_layout.addWidget(btn, r, c)
                row_btns.append(btn)
            self.buttons.append(row_btns)

    def _on_button_pressed(self) -> None:
        if not self.board.game_over:
            self.smiley_btn.setText(SYMBOLS["face_click"])

    def _on_left_click(self, row: int, col: int) -> None:
        if self.board.game_over:
            return

        self.smiley_btn.setText(SYMBOLS["face_normal"])

        if self.board.is_first_click:
            self.timer.start()

        use_safe_start = self.action_safe_start.isChecked()
        opened_coords = self.board.reveal_cell(row, col, safe_start=use_safe_start)
        for r, c in opened_coords:
            cell = self.board.grid[r][c]
            self.buttons[r][c].set_open(
                number=cell.adjacent_mines,
                is_mine=cell.is_mine,
                exploded=(cell.is_mine and (r, c) == (row, col)),
            )

        if self.board.game_over:
            self._handle_game_over()

    def _on_right_click(self, row: int, col: int) -> None:
        if self.board.game_over:
            return

        self.smiley_btn.setText(SYMBOLS["face_normal"])
        allow_q = self.action_marks.isChecked()
        new_mark = self.board.toggle_mark(row, col, allow_question=allow_q)
        self.buttons[row][col].set_mark(new_mark)
        self._update_mines_display()

    def _handle_game_over(self) -> None:
        self.timer.stop()
        if self.board.is_victory:
            self.smiley_btn.setText(SYMBOLS["face_win"])
            self._update_mines_display(force_zero=True)
            for r in range(self.rows):
                for c in range(self.cols):
                    if self.board.grid[r][c].is_mine:
                        self.buttons[r][c].set_mark("flag")
        else:
            self.smiley_btn.setText(SYMBOLS["face_lose"])
            for r in range(self.rows):
                for c in range(self.cols):
                    cell = self.board.grid[r][c]
                    if cell.is_mine and not cell.is_open:
                        self.buttons[r][c].set_open(is_mine=True)

    def _on_tick(self) -> None:
        if self.elapsed_seconds < MAX_TIMER:
            self.elapsed_seconds += 1
            self._update_timer_display()

    def _update_timer_display(self) -> None:
        self.timer_label.setText(f"{self.elapsed_seconds:03d}")

    def _update_mines_display(self, force_zero: bool = False) -> None:
        val = 0 if force_zero else max(-99, min(999, self.board.remaining_mines))
        text = f"{val:03d}" if val >= 0 else f"-{abs(val):02d}"
        self.mines_label.setText(text)

    def _open_custom_dialog(self) -> None:
        dlg = CustomBoardDialog(self.rows, self.cols, self.mines_count, self)
        if dlg.exec_() == QDialog.Accepted:
            r, c, m = dlg.get_values()
            self.change_difficulty(r, c, m)

    def _show_rules(self) -> None:
        QMessageBox.information(
            self,
            "Zasady gry",
            "Celem gry jest odkrycie wszystkich pól niezawierających min.\n\n"
            "• Lewy przycisk myszy: odkryj pole\n"
            "• Prawy przycisk myszy: postaw flagę lub znak zapytania\n"
            "• Cyfra oznacza liczbę min na sąsiednich 8 polach."
        )

