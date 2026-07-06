"""Unbeatable TicTacToe AI using the minimax algorithm.

The search is tiny (at most 9! leaf nodes, far fewer in practice) so plain
minimax is effectively instant. Alpha-beta pruning is included to keep the
search lean and to illustrate the technique. Terminal scores are weighted by
search depth so the AI prefers to win as quickly as possible and to delay an
unavoidable loss for as long as possible.
"""

from __future__ import annotations

from typing import Optional

from .tictactoe.game import Board, other_player

# A win/loss is scored relative to this base so that depth weighting never
# changes the sign of the result (depth on a 3x3 board is at most 9).
_WIN_SCORE = 10


def _minimax(board: Board, ai_player: str, current_player: str,
             depth: int, alpha: int, beta: int) -> int:
    """Return the minimax value of ``board`` from ``ai_player``'s perspective."""
    winner = board.winner()
    if winner == ai_player:
        return _WIN_SCORE - depth          # prefer faster wins
    if winner is not None:
        return depth - _WIN_SCORE          # prefer slower losses
    if board.is_full():
        return 0                           # draw

    maximizing = current_player == ai_player
    next_player = other_player(current_player)

    if maximizing:
        best = -_WIN_SCORE - 1
        for move in board.available_moves():
            child = board.copy()
            child.make_move(move, current_player)
            score = _minimax(child, ai_player, next_player, depth + 1, alpha, beta)
            best = max(best, score)
            alpha = max(alpha, best)
            if alpha >= beta:
                break
        return best

    best = _WIN_SCORE + 1
    for move in board.available_moves():
        child = board.copy()
        child.make_move(move, current_player)
        score = _minimax(child, ai_player, next_player, depth + 1, alpha, beta)
        best = min(best, score)
        beta = min(beta, best)
        if alpha >= beta:
            break
    return best


def best_move(board: Board, ai_player: str) -> Optional[int]:
    """Return the optimal cell index for ``ai_player`` to play.

    Returns ``None`` if there are no moves available (the board is full).
    """
    moves = board.available_moves()
    if not moves:
        return None

    best_score = -_WIN_SCORE - 1
    chosen = moves[0]
    next_player = other_player(ai_player)

    for move in moves:
        child = board.copy()
        child.make_move(move, ai_player)
        score = _minimax(child, ai_player, next_player, depth=1,
                         alpha=-_WIN_SCORE - 1, beta=_WIN_SCORE + 1)
        if score > best_score:
            best_score = score
            chosen = move

    return chosen
