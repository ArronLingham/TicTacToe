"""Core TicTacToe rules and board state.

This module is pure Python with no GUI dependency so it can be reused by the
tkinter interface and exercised directly in unit tests.
"""

from __future__ import annotations

from typing import List, Optional

EMPTY = " "
PLAYER_X = "X"
PLAYER_O = "O"

# Every winning triple of cell indices on a flat 9-cell board:
#   0 | 1 | 2
#   3 | 4 | 5
#   6 | 7 | 8
WIN_LINES = (
    (0, 1, 2),  # top row
    (3, 4, 5),  # middle row
    (6, 7, 8),  # bottom row
    (0, 3, 6),  # left column
    (1, 4, 7),  # middle column
    (2, 5, 8),  # right column
    (0, 4, 8),  # main diagonal
    (2, 4, 6),  # anti-diagonal
)


def other_player(player: str) -> str:
    """Return the opponent of ``player``."""
    return PLAYER_O if player == PLAYER_X else PLAYER_X


class Board:
    """Mutable TicTacToe board.

    The board is a flat list of nine cells, each holding :data:`EMPTY`,
    :data:`PLAYER_X`, or :data:`PLAYER_O`. ``current_player`` tracks whose turn
    it is for normal turn-based play.
    """

    def __init__(self, cells: Optional[List[str]] = None,
                 current_player: str = PLAYER_X) -> None:
        if cells is None:
            self.cells: List[str] = [EMPTY] * 9
        else:
            if len(cells) != 9:
                raise ValueError("A board must have exactly 9 cells")
            self.cells = list(cells)
        self.current_player = current_player

    # -- queries ---------------------------------------------------------
    def available_moves(self) -> List[int]:
        """Return the indices of all empty cells."""
        return [i for i, cell in enumerate(self.cells) if cell == EMPTY]

    def winner(self) -> Optional[str]:
        """Return :data:`PLAYER_X`/:data:`PLAYER_O` if someone has won, else ``None``."""
        for a, b, c in WIN_LINES:
            if self.cells[a] != EMPTY and self.cells[a] == self.cells[b] == self.cells[c]:
                return self.cells[a]
        return None

    def winning_line(self) -> Optional[tuple]:
        """Return the winning triple of indices, or ``None`` if there is no winner."""
        for line in WIN_LINES:
            a, b, c = line
            if self.cells[a] != EMPTY and self.cells[a] == self.cells[b] == self.cells[c]:
                return line
        return None

    def is_full(self) -> bool:
        """Return ``True`` when there are no empty cells left."""
        return EMPTY not in self.cells

    def is_draw(self) -> bool:
        """Return ``True`` when the board is full and nobody has won."""
        return self.is_full() and self.winner() is None

    def is_game_over(self) -> bool:
        """Return ``True`` when the game has ended (win or draw)."""
        return self.winner() is not None or self.is_full()

    # -- mutation --------------------------------------------------------
    def make_move(self, index: int, player: Optional[str] = None) -> None:
        """Place a mark at ``index``.

        If ``player`` is omitted the move is made for ``current_player`` and the
        turn is then passed to the opponent. Raises :class:`ValueError` if the
        index is out of range or the cell is already taken.
        """
        if not 0 <= index < 9:
            raise ValueError(f"Cell index must be in 0..8, got {index}")
        if self.cells[index] != EMPTY:
            raise ValueError(f"Cell {index} is already taken")

        if player is None:
            self.cells[index] = self.current_player
            self.current_player = other_player(self.current_player)
        else:
            self.cells[index] = player

    def reset(self, current_player: str = PLAYER_X) -> None:
        """Clear the board and set whose turn it is."""
        self.cells = [EMPTY] * 9
        self.current_player = current_player

    def copy(self) -> "Board":
        """Return an independent copy of this board (used by the AI search)."""
        return Board(self.cells, self.current_player)

    # -- dunders ---------------------------------------------------------
    def __str__(self) -> str:
        rows = []
        for r in range(3):
            rows.append(" " + " | ".join(self.cells[r * 3:r * 3 + 3]) + " ")
        return "\n---+---+---\n".join(rows)

    def __repr__(self) -> str:
        return f"Board(cells={self.cells!r}, current_player={self.current_player!r})"
