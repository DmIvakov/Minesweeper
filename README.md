# 💣 Minesweeper (Saper) — PyQt5

A classic Windows 95-style **Minesweeper** clone built with Python and **PyQt5**, featuring a Polish-localized UI.

![Python](https://shields.io)
![PyQt5](https://shields.io)

## ✨ Features
* **Classic Difficulty Levels:** Beginner (`8x8`, 10 mines), Intermediate (`16x16`, 40 mines), and Expert (`16x30`, 99 mines).
* **Custom Board:** Configure custom grid dimensions (`8–24` rows × `8–30` columns) and mine counts.
* **Safe Start (`3x3`) Toggle:** Switch between guaranteed safe-zone first clicks (`3x3`) and strict classic mode (`1x1`) in the *Opcje* menu.
* **Question Marks (`?`):** Optional cell flagging toggle (`Flag -> Question -> Clear`).
* **Retro LED Displays:** Styled 7-segment-like mine counter, timer, and reactive smiley reset button.

## 📁 Project Structure
```text
Minesweeper/
├── config/
│   └── settings.py      # Constants, color palettes, QSS styles, and paths
├── etc/
│   └── icon.ico         # Application icon for the executable build
├── src/
│   ├── board.py         # Core game logic (decoupled from GUI)
│   ├── widgets.py       # Custom cell buttons and custom board dialog
│   └── window.py        # Main application window and event handlers
├── ui/
│   └── layout.ui        # Qt Designer XML interface layout
├── main.py              # Application entry point
└── requirements.txt     # Project dependencies
```

## 🚀 Run from Source

1. Clone the repository:
   ```bash
   git clone https://github.com
   cd Minesweeper
   ```
2. Install dependencies (**Python 3.12+**):
   ```bash
   pip install -r requirements.txt
   ```
3. Launch the game:
   ```bash
   python main.py
   ```

## 🛠️ Build Executable (.exe)

To package the application into a standalone Windows executable using **PyInstaller**:

1. Install PyInstaller:
   ```bash
   pip install pyinstaller
   ```
2. Run the build command:
   ```bash
   pyinstaller --noconfirm --onefile --windowed --name "Minesweeper" --icon "etc/icon.ico" --add-data "ui/layout.ui;ui" main.py
   ```
3. The compiled **`Minesweeper.exe`** will be generated inside the `dist/` folder.

## 📦 Download Pre-built Release
A ready-to-run Windows executable (`Minesweeper.exe`) that requires no Python installation is available in the **[Releases](https://github.com)** section.
