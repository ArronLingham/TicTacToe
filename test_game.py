"""Unit tests for the core board rules in :mod:`tictactoe.game`."""

import unittest

from tictactoe.game import (
    Board,
    EMPTY,
    PLAYER_O,
    PLAYER_X,
    WIN_LINES,
    other_player,
)


class BoardBasicsTest(unittest.TestCase):
    def test_new_board_is_empty(self):
        board = Board()
        self.assertEqual(board.cells, [EMPTY] * 9)
        self.assertEqual(board.current_player, PLAYER_X)
        self.assertEqual(board.available_moves(), list(range(9)))
        self.assertIsNone(board.winner())
        self.assertFalse(board.is_full())
        self.assertFalse(board.is_game_over())

    def test_make_move_toggles_player(self):
        board = Board()
        board.make_move(0)
        self.assertEqual(board.cells[0], PLAYER_X)
        self.assertEqual(board.current_player, PLAYER_O)
        board.make_move(1)
        self.assertEqual(board.cells[1], PLAYER_O)
        self.assertEqual(board.current_player, PLAYER_X)

    def test_make_move_with_explicit_player_does_not_toggle(self):
        board = Board()
        board.make_move(4, PLAYER_O)
        self.assertEqual(board.cells[4], PLAYER_O)
        self.assertEqual(board.current_player, PLAYER_X)  # unchanged

    def test_make_move_rejects_taken_cell(self):
        board = Board()
        board.make_move(0)
        with self.assertRaises(ValueError):
            board.make_move(0)

    def test_make_move_rejects_out_of_range(self):
        board = Board()
        for bad in (-1, 9, 100):
            with self.assertRaises(ValueError):
                board.make_move(bad)

    def test_available_moves_shrinks(self):
        board = Board()
        board.make_move(0)
        board.make_move(8)
        self.assertNotIn(0, board.available_moves())
        self.assertNotIn(8, board.available_moves())
        self.assertEqual(len(board.available_moves()), 7)

    def test_reset_clears_board(self):
        board = Board()
        board.make_move(0)
        board.reset()
        self.assertEqual(board.cells, [EMPTY] * 9)
        self.assertEqual(board.current_player, PLAYER_X)

    def test_copy_is_independent(self):
        board = Board()
        board.make_move(0)
        clone = board.copy()
        clone.make_move(1)
        self.assertEqual(board.cells[1], EMPTY)  # original unaffected
        self.assertNotEqual(board.cells, clone.cells)

    def test_other_player(self):
        self.assertEqual(other_player(PLAYER_X), PLAYER_O)
        self.assertEqual(other_player(PLAYER_O), PLAYER_X)


class WinDetectionTest(unittest.TestCase):
    def test_each_win_line_detected(self):
        # Every winning triple should be recognised for both marks.
        for player in (PLAYER_X, PLAYER_O):
            for line in WIN_LINES:
                board = Board()
                for idx in line:
                    board.cells[idx] = player
                self.assertEqual(board.winner(), player, msg=f"line {line}")
                self.assertEqual(board.winning_line(), line)
                self.assertTrue(board.is_game_over())

    def test_no_false_positive(self):
        # A board with no three-in-a-row has no winner.
        board = Board(
            [
                PLAYER_X, PLAYER_O, PLAYER_X,
                PLAYER_X, PLAYER_O, PLAYER_O,
                PLAYER_O, PLAYER_X, PLAYER_X,
            ]
        )
        self.assertIsNone(board.winner())
        self.assertIsNone(board.winning_line())

    def test_draw_detection(self):
        # Full board, no winner -> draw.
        board = Board(
            [
                PLAYER_X, PLAYER_O, PLAYER_X,
                PLAYER_X, PLAYER_O, PLAYER_O,
                PLAYER_O, PLAYER_X, PLAYER_X,
            ]
        )
        self.assertTrue(board.is_full())
        self.assertTrue(board.is_draw())
        self.assertTrue(board.is_game_over())

    def test_win_is_not_a_draw(self):
        board = Board(
            [
                PLAYER_X, PLAYER_X, PLAYER_X,
                PLAYER_O, PLAYER_O, EMPTY,
                EMPTY, EMPTY, EMPTY,
            ]
        )
        self.assertEqual(board.winner(), PLAYER_X)
        self.assertFalse(board.is_draw())


if __name__ == "__main__":
    unittest.main()
