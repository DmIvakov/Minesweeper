import sys
from PyQt5.QtWidgets import QApplication
from src.window import MinesweeperWindow


def main() -> None:
    app = QApplication(sys.argv)
    window = MinesweeperWindow()
    window.show()
    sys.exit(app.exec_())


if __name__ == "__main__":
    main()
