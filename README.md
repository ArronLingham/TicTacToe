# TicTacToe

A classic TicTacToe game in Python with a clickable **tkinter** interface.

- **Two Players** – two humans take turns on the same machine (hot-seat).
- **Vs Computer** – play against an **unbeatable** AI powered by the
  [minimax](https://en.wikipedia.org/wiki/Minimax) algorithm. Choose to play
  X (move first) or O (move second). The best you can do is draw.

The game logic and AI are pure Python with no third-party dependencies; only
the standard library is used.

## Requirements

- **Python 3.8+**
- **tkinter** – bundled with most Python installations. If it is missing on
  Linux, install it with your package manager, e.g.:
  ```bash
  sudo apt-get install python3-tk
  ```

## Running the game

From the project root:

```bash
python -m tictactoe
```

Pick a mode from the menu, then click cells to place your mark. Use
**New Game** to restart the current mode or **Back to Menu** to switch modes.

## How to play

1. Players alternate placing their mark (X or O) on the 3×3 grid.
2. The first player to line up three of their marks in a row, column, or
   diagonal wins.
3. If all nine cells fill up with no three-in-a-row, the game is a draw.

In **Vs Computer** mode the AI plays perfectly, so it will never lose.

## Project layout

```
tictactoe/
├── __init__.py
├── game.py        # Board state and rules (pure Python)
├── ai.py          # Unbeatable minimax AI
├── gui.py         # tkinter interface
└── __main__.py    # `python -m tictactoe` entry point
tests/
├── test_game.py   # rules: moves, win/draw detection
└── test_ai.py     # AI tactics + "never loses" guarantee
```

## Running the tests

The tests use the standard-library `unittest` module (no extra dependencies):

```bash
python -m unittest discover -s tests -v
```

The AI's "unbeatable" guarantee is verified by `tests/test_ai.py`, which plays
the AI against every possible sequence of opponent moves and asserts it never
loses.
