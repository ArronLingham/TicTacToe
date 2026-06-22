"""TicTacToe game package.

A small TicTacToe game with a tkinter GUI, supporting two-player (hot-seat)
play and a single-player mode against an unbeatable minimax AI.

The game logic (:mod:`tictactoe.game`) and AI (:mod:`tictactoe.ai`) are pure
Python with no GUI dependency, so they can be used and tested independently of
the tkinter interface in :mod:`tictactoe.gui`.
"""

from .game import Board, EMPTY, PLAYER_X, PLAYER_O, WIN_LINES
from .ai import best_move

__all__ = [
    "Board",
    "EMPTY",
    "PLAYER_X",
    "PLAYER_O",
    "WIN_LINES",
    "best_move",
]

__version__ = "1.0.0"
