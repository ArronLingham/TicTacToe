"""Unit tests for the minimax AI in :mod:`tictactoe.ai`.

The headline guarantee is that the AI is *unbeatable*: played out against every
possible sequence of opponent moves, it never loses.
"""

import unittest

from tictactoe.ai import best_move
from tictactoe.game import Board, EMPTY, PLAYER_O, PLAYER_X, other_player


class TacticalTest(unittest.TestCase):
    def test_takes_immediate_win(self):
        # X has two in a row at 0,1; the winning move is 2.
        board = Board(
            [
                PLAYER_X, PLAYER_X, EMPTY,
                PLAYER_O, PLAYER_O, EMPTY,
                EMPTY, EMPTY, EMPTY,
            ],
            current_player=PLAYER_X,
        )
        self.assertEqual(best_move(board, PLAYER_X), 2)

    def test_blocks_opponent_win(self):
        # O threatens to win at 2 (has 0,1); X must block at 2.
        board = Board(
            [
                PLAYER_O, PLAYER_O, EMPTY,
                PLAYER_X, EMPTY, EMPTY,
                EMPTY, EMPTY, EMPTY,
            ],
            current_player=PLAYER_X,
        )
        self.assertEqual(best_move(board, PLAYER_X), 2)

    def test_prefers_winning_over_blocking(self):
        # X can win immediately at 2, or block O at 5. It should take the win.
        board = Board(
            [
                PLAYER_X, PLAYER_X, EMPTY,
                PLAYER_O, PLAYER_O, EMPTY,
                EMPTY, EMPTY, EMPTY,
            ],
            current_player=PLAYER_X,
        )
        self.assertEqual(best_move(board, PLAYER_X), 2)

    def test_no_move_on_full_board(self):
        board = Board(
            [
                PLAYER_X, PLAYER_O, PLAYER_X,
                PLAYER_X, PLAYER_O, PLAYER_O,
                PLAYER_O, PLAYER_X, PLAYER_X,
            ]
        )
        self.assertIsNone(best_move(board, PLAYER_X))


def _ai_never_loses(board: Board, ai_player: str, to_move: str) -> bool:
    """Recursively verify the AI never loses from this position.

    On the AI's turn it plays its single optimal move; on the opponent's turn
    every legal reply is explored. Returns ``True`` if the AI wins or draws on
    every line, ``False`` if any line ends in an AI loss.
    """
    if board.is_game_over():
        return board.winner() != other_player(ai_player)

    if to_move == ai_player:
        move = best_move(board, ai_player)
        child = board.copy()
        child.make_move(move, ai_player)
        return _ai_never_loses(child, ai_player, other_player(to_move))

    # Opponent's turn: try every possible move.
    for move in board.available_moves():
        child = board.copy()
        child.make_move(move, to_move)
        if not _ai_never_loses(child, ai_player, other_player(to_move)):
            return False
    return True


class UnbeatableTest(unittest.TestCase):
    def test_never_loses_as_first_player(self):
        board = Board()
        self.assertTrue(_ai_never_loses(board, PLAYER_X, to_move=PLAYER_X))

    def test_never_loses_as_second_player(self):
        board = Board()
        self.assertTrue(_ai_never_loses(board, PLAYER_O, to_move=PLAYER_X))

    def test_self_play_is_a_draw(self):
        # Two perfect players should always draw.
        board = Board()
        to_move = PLAYER_X
        while not board.is_game_over():
            move = best_move(board, to_move)
            board.make_move(move, to_move)
            to_move = other_player(to_move)
        self.assertIsNone(board.winner())
        self.assertTrue(board.is_draw())


if __name__ == "__main__":
    unittest.main()
