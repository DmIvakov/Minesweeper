import random


class Cell:
    def __init__(self):
        self.is_mine: bool = False
        self.is_open: bool = False
        self.mark: str | None = None  # None, 'flag', 'question'
        self.adjacent_mines: int = 0


class MinesweeperBoard:
    def __init__(self, rows: int, cols: int, mines_count: int):
        self.rows = rows
        self.cols = cols
        self.mines_count = mines_count
        self.grid: list[list[Cell]] = [[Cell() for _ in range(cols)] for _ in range(rows)]

        self.is_first_click: bool = True
        self.game_over: bool = False
        self.is_victory: bool = False
        self.flags_placed: int = 0

    def _get_neighbors(self, row: int, col: int) -> list[tuple[int, int]]:
        neighbors = []
        for r in range(max(0, row - 1), min(self.rows, row + 2)):
            for c in range(max(0, col - 1), min(self.cols, col + 2)):
                if (r, c) != (row, col):
                    neighbors.append((r, c))
        return neighbors

    def _place_mines(self, safe_row: int, safe_col: int, safe_start: bool = True) -> None:
        safe_zone = {(safe_row, safe_col)}
        if safe_start:
            safe_zone.update(self._get_neighbors(safe_row, safe_col))

        all_coords = [
            (r, c) for r in range(self.rows) for c in range(self.cols)
            if (r, c) not in safe_zone
        ]

        if len(all_coords) < self.mines_count:
            all_coords = [
                (r, c) for r in range(self.rows) for c in range(self.cols)
                if (r, c) != (safe_row, safe_col)
            ]

        mine_coords = random.sample(all_coords, self.mines_count)

        for r, c in mine_coords:
            self.grid[r][c].is_mine = True

        for r in range(self.rows):
            for c in range(self.cols):
                if not self.grid[r][c].is_mine:
                    self.grid[r][c].adjacent_mines = sum(
                        1 for nr, nc in self._get_neighbors(r, c)
                        if self.grid[nr][nc].is_mine
                    )

    def toggle_mark(self, row: int, col: int, allow_question: bool = False) -> str | None:
        cell = self.grid[row][col]
        if self.game_over or cell.is_open:
            return cell.mark

        if cell.mark is None:
            cell.mark = "flag"
            self.flags_placed += 1
        elif cell.mark == "flag":
            self.flags_placed -= 1
            cell.mark = "question" if allow_question else None
        else:
            cell.mark = None

        return cell.mark

    def reveal_cell(self, row: int, col: int, safe_start: bool = True) -> list[tuple[int, int]]:
        if self.game_over:
            return []

        cell = self.grid[row][col]
        if cell.is_open or cell.mark == "flag":
            return []

        if self.is_first_click:
            self._place_mines(row, col, safe_start=safe_start)
            self.is_first_click = False

        if cell.is_mine:
            cell.is_open = True
            self.game_over = True
            self.is_victory = False
            return [(row, col)]

        opened = []
        stack = [(row, col)]

        while stack:
            r, c = stack.pop()
            curr = self.grid[r][c]
            if curr.is_open or curr.mark == "flag":
                continue

            curr.is_open = True
            curr.mark = None
            opened.append((r, c))

            if curr.adjacent_mines == 0:
                for nr, nc in self._get_neighbors(r, c):
                    if not self.grid[nr][nc].is_open:
                        stack.append((nr, nc))

        self._check_victory()
        return opened

    def _check_victory(self) -> None:
        closed_non_mines = sum(
            1 for r in range(self.rows) for c in range(self.cols)
            if not self.grid[r][c].is_open and not self.grid[r][c].is_mine
        )
        if closed_non_mines == 0:
            self.game_over = True
            self.is_victory = True

    @property
    def remaining_mines(self) -> int:
        return self.mines_count - self.flags_placed
