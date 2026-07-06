"""tkinter graphical interface for TicTacToe.

Supports two play modes:

* **Two Players** - two humans take turns on the same machine (hot-seat).
* **Vs Computer** - one human plays against the unbeatable minimax AI; the
  human may choose to play X (move first) or O (move second).

This module is import-safe: no ``Tk()`` root is created at import time, only
inside :class:`TicTacToeGUI` / :func:`main`. That lets the module be imported
in a headless environment (e.g. for a smoke test) without needing a display.
"""

from __future__ import annotations

import tkinter as tk
from tkinter import font as tkfont

from .tictactoe.ai import best_move
from .tictactoe.game import Board, EMPTY, PLAYER_O, PLAYER_X

# Colours for the two marks and UI accents.
COLOR_X = "#1565c0"      # blue
COLOR_O = "#c62828"      # red
COLOR_BG = "#fafafa"
COLOR_WIN = "#c8e6c9"    # highlight winning line (light green)
COLOR_CELL = "#ffffff"


class TicTacToeGUI:
    """The TicTacToe application window and its two screens (menu / game)."""

    def __init__(self, root: tk.Tk) -> None:
        self.root = root
        self.root.title("TicTacToe")
        self.root.configure(bg=COLOR_BG)
        self.root.minsize(360, 440)

        self.board = Board()

        # Game configuration, set when a game starts from the menu.
        self.vs_computer = True
        self.human_player = PLAYER_X      # which mark the human controls
        self.ai_player = PLAYER_O

        # Fonts.
        self.cell_font = tkfont.Font(family="Helvetica", size=36, weight="bold")
        self.status_font = tkfont.Font(family="Helvetica", size=16, weight="bold")
        self.title_font = tkfont.Font(family="Helvetica", size=28, weight="bold")
        self.button_font = tkfont.Font(family="Helvetica", size=14)

        # Containers that hold each screen; created lazily.
        self.menu_frame: tk.Frame | None = None
        self.game_frame: tk.Frame | None = None
        self.cell_buttons: list[tk.Button] = []
        self.status_label: tk.Label | None = None

        self.show_menu()

    # ------------------------------------------------------------------ menu
    def show_menu(self) -> None:
        """Build and display the start menu, where the player picks a mode."""
        self._clear_screen()
        self.menu_frame = tk.Frame(self.root, bg=COLOR_BG, padx=20, pady=20)
        self.menu_frame.pack(fill="both", expand=True)

        tk.Label(
            self.menu_frame, text="TicTacToe", font=self.title_font, bg=COLOR_BG
        ).pack(pady=(10, 4))
        tk.Label(
            self.menu_frame,
            text="Choose a game mode",
            font=self.button_font,
            bg=COLOR_BG,
            fg="#555555",
        ).pack(pady=(0, 20))

        tk.Button(
            self.menu_frame,
            text="Two Players",
            font=self.button_font,
            width=22,
            height=2,
            command=self._start_two_player,
        ).pack(pady=6)

        tk.Label(
            self.menu_frame,
            text="Vs Computer (unbeatable)",
            font=self.button_font,
            bg=COLOR_BG,
            fg="#555555",
        ).pack(pady=(20, 4))

        row = tk.Frame(self.menu_frame, bg=COLOR_BG)
        row.pack()
        tk.Button(
            row,
            text="Play as X\n(go first)",
            font=self.button_font,
            width=10,
            height=2,
            fg=COLOR_X,
            command=lambda: self._start_vs_computer(PLAYER_X),
        ).pack(side="left", padx=6)
        tk.Button(
            row,
            text="Play as O\n(go second)",
            font=self.button_font,
            width=10,
            height=2,
            fg=COLOR_O,
            command=lambda: self._start_vs_computer(PLAYER_O),
        ).pack(side="left", padx=6)

    def _start_two_player(self) -> None:
        self.vs_computer = False
        self.human_player = PLAYER_X
        self.ai_player = PLAYER_O
        self._start_game()

    def _start_vs_computer(self, human_player: str) -> None:
        self.vs_computer = True
        self.human_player = human_player
        self.ai_player = PLAYER_O if human_player == PLAYER_X else PLAYER_X
        self._start_game()

    # ------------------------------------------------------------------ game
    def _start_game(self) -> None:
        """Reset state and build the game screen, then kick off the AI if needed."""
        self.board.reset(current_player=PLAYER_X)
        self._build_game_screen()
        self._refresh_status()
        # If the computer plays X it moves first.
        if self.vs_computer and self.board.current_player == self.ai_player:
            self.root.after(300, self._computer_move)

    def _build_game_screen(self) -> None:
        self._clear_screen()
        self.game_frame = tk.Frame(self.root, bg=COLOR_BG, padx=16, pady=16)
        self.game_frame.pack(fill="both", expand=True)

        self.status_label = tk.Label(
            self.game_frame, text="", font=self.status_font, bg=COLOR_BG
        )
        self.status_label.pack(pady=(0, 12))

        grid = tk.Frame(self.game_frame, bg="#cccccc")
        grid.pack()

        self.cell_buttons = []
        for i in range(9):
            btn = tk.Button(
                grid,
                text=EMPTY,
                font=self.cell_font,
                width=3,
                height=1,
                bg=COLOR_CELL,
                activebackground="#eeeeee",
                command=lambda idx=i: self._on_cell_click(idx),
            )
            btn.grid(row=i // 3, column=i % 3, padx=2, pady=2, sticky="nsew")
            self.cell_buttons.append(btn)

        controls = tk.Frame(self.game_frame, bg=COLOR_BG)
        controls.pack(pady=(16, 0))
        tk.Button(
            controls,
            text="New Game",
            font=self.button_font,
            width=12,
            command=self._new_game,
        ).pack(side="left", padx=6)
        tk.Button(
            controls,
            text="Back to Menu",
            font=self.button_font,
            width=12,
            command=self.show_menu,
        ).pack(side="left", padx=6)

    def _new_game(self) -> None:
        """Restart the current mode with a fresh board."""
        self._start_game()

    # --------------------------------------------------------------- gameplay
    def _on_cell_click(self, index: int) -> None:
        if self.board.is_game_over() or self.board.cells[index] != EMPTY:
            return
        # In vs-computer mode, only allow clicks on the human's turn.
        if self.vs_computer and self.board.current_player != self.human_player:
            return

        self.board.make_move(index)
        self._render_board()

        if self.board.is_game_over():
            self._finish_game()
            return

        self._refresh_status()
        if self.vs_computer and self.board.current_player == self.ai_player:
            self._set_board_enabled(False)
            # Defer so the human's move is painted before the AI "thinks".
            self.root.after(300, self._computer_move)

    def _computer_move(self) -> None:
        if self.board.is_game_over():
            return
        move = best_move(self.board, self.ai_player)
        if move is not None:
            self.board.make_move(move)
            self._render_board()

        if self.board.is_game_over():
            self._finish_game()
        else:
            self._set_board_enabled(True)
            self._refresh_status()

    def _finish_game(self) -> None:
        winner = self.board.winner()
        if winner is not None:
            line = self.board.winning_line()
            if line:
                for idx in line:
                    self.cell_buttons[idx].configure(bg=COLOR_WIN)
            self._set_status(f"{winner} wins!")
        else:
            self._set_status("It's a draw!")
        self._set_board_enabled(False)

    # ----------------------------------------------------------------- render
    def _render_board(self) -> None:
        for i, mark in enumerate(self.board.cells):
            btn = self.cell_buttons[i]
            btn.configure(text=mark)
            if mark == PLAYER_X:
                btn.configure(fg=COLOR_X, disabledforeground=COLOR_X)
            elif mark == PLAYER_O:
                btn.configure(fg=COLOR_O, disabledforeground=COLOR_O)

    def _set_board_enabled(self, enabled: bool) -> None:
        state = tk.NORMAL if enabled else tk.DISABLED
        for btn in self.cell_buttons:
            btn.configure(state=state)

    def _refresh_status(self) -> None:
        current = self.board.current_player
        if self.vs_computer:
            who = "Your turn" if current == self.human_player else "Computer thinking..."
            self._set_status(f"{who} ({current})")
        else:
            self._set_status(f"{current}'s turn")

    def _set_status(self, text: str) -> None:
        if self.status_label is not None:
            self.status_label.configure(text=text)

    # ------------------------------------------------------------------ utils
    def _clear_screen(self) -> None:
        for frame in (self.menu_frame, self.game_frame):
            if frame is not None:
                frame.destroy()
        self.menu_frame = None
        self.game_frame = None
        self.cell_buttons = []
        self.status_label = None


def main() -> None:
    """Launch the TicTacToe GUI."""
    root = tk.Tk()
    TicTacToeGUI(root)
    root.mainloop()


if __name__ == "__main__":
    main()
