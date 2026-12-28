import os
import sys
import unittest

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

import board
from MCTS import MCTSBot
from minmax import MinimaxBot

HUMAN, AI = 1, 2


def position(pieces):
    b = board.create_board()
    for row, col, player in pieces:
        b[row][col] = player
    return b


# both sides have three in a column: the side to move should win, not block
RACE = [(5, 6, AI), (4, 6, AI), (3, 6, AI), (5, 0, HUMAN), (4, 0, HUMAN), (3, 0, HUMAN)]
# only the human threatens, so the AI has to block column 0
THREAT = [(5, 0, HUMAN), (4, 0, HUMAN), (3, 0, HUMAN), (5, 6, AI), (4, 6, AI)]


class BotTests(unittest.TestCase):
    def test_minimax_takes_the_win(self):
        self.assertEqual(MinimaxBot(4).get_move(position(RACE), AI), 6)

    def test_minimax_blocks(self):
        self.assertEqual(MinimaxBot(4).get_move(position(THREAT), AI), 0)

    def test_mcts_plays_for_the_side_to_move(self):
        self.assertEqual(MCTSBot(2000).get_move(position(RACE), AI), 6)
        self.assertEqual(MCTSBot(2000).get_move(position(RACE), HUMAN), 0)

    def test_mcts_blocks(self):
        self.assertEqual(MCTSBot(3000).get_move(position(THREAT), AI), 0)


class BoardTests(unittest.TestCase):
    def test_wins_in_every_direction(self):
        lines = {
            "horizontal": [(5, c) for c in range(4)],
            "vertical": [(r, 0) for r in range(2, 6)],
            "diagonal down": [(r, r) for r in range(4)],
            "diagonal up": [(5 - i, i) for i in range(4)],
        }
        for name, cells in lines.items():
            with self.subTest(name):
                self.assertTrue(board.winning_move(position([(r, c, HUMAN) for r, c in cells]), HUMAN))
                self.assertFalse(board.winning_move(position([(r, c, HUMAN) for r, c in cells[:3]]), HUMAN))


if __name__ == "__main__":
    unittest.main()
