import os
import pickle
import socket
import sys
import threading
import time
import unittest

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from server import ConnectFourServer


def free_port():
    with socket.socket() as s:
        s.bind(("127.0.0.1", 0))
        return s.getsockname()[1]


def receive(conn):
    def exactly(n):
        data = b""
        while len(data) < n:
            chunk = conn.recv(n - len(data))
            if not chunk:
                raise ConnectionError("closed")
            data += chunk
        return data

    return pickle.loads(exactly(int.from_bytes(exactly(4), "big")))


class ServerTests(unittest.TestCase):
    def setUp(self):
        port = free_port()
        self.thread = threading.Thread(target=ConnectFourServer("127.0.0.1", port).start, daemon=True)
        self.thread.start()
        self.conns = []
        while len(self.conns) < 2:
            try:
                self.conns.append(socket.create_connection(("127.0.0.1", port), timeout=5))
            except ConnectionRefusedError:
                time.sleep(0.05)
        self.addCleanup(lambda: [c.close() for c in self.conns])

    def both(self):
        states = [receive(c) for c in self.conns]
        self.assertTrue((states[0]["board"] == states[1]["board"]).all())
        return states[0]

    def move(self, player, column):
        self.conns[player - 1].sendall(bytes([column]))

    def test_full_game_reaches_both_clients(self):
        self.assertEqual(self.both()["player"], 1)
        for player, column in [(1, 1), (2, 2)] * 3:
            self.move(player, column)
            self.assertIsNone(self.both()["winner"])
        self.move(1, 1)
        self.assertEqual(self.both()["winner"], 1)
        self.thread.join(5)
        self.assertFalse(self.thread.is_alive())

    def test_out_of_turn_and_invalid_moves_are_ignored(self):
        self.both()
        self.move(2, 4)
        time.sleep(0.1)
        self.move(1, 9)
        self.move(1, 3)
        state = self.both()
        self.assertEqual(state["player"], 2)
        self.assertEqual((state["board"] != 0).sum(), 1)
        self.assertEqual(state["board"][5][2], 1)


if __name__ == "__main__":
    unittest.main()
