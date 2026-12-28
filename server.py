import pickle
import select
import socket

import board as bd


class ConnectFourServer:
    """Hosts one game between two TCP clients.

    Client -> server: one byte, the chosen column (1-7).
    Server -> client: a 4-byte big-endian length, then a pickled dict with the
    board, the player to move and the winner (None while the game is running,
    0 for a draw).
    """

    def __init__(self, host, port):
        self.host = host
        self.port = port
        self.server_socket = None
        self.board_array = None
        self.clients = []

    def start(self):
        self.server_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        self.server_socket.bind((self.host, self.port))
        self.server_socket.listen(2)
        print(f"Server listening on {self.host}:{self.port}")

        self.board_array = bd.create_board()
        while len(self.clients) < 2:
            conn, addr = self.server_socket.accept()
            print(f"New connection from {addr}")
            self.clients.append(conn)

        try:
            self.run_game()
        except OSError as e:
            print(f"Connection lost: {e}")
        finally:
            for conn in self.clients:
                conn.close()
            self.server_socket.close()

    def run_game(self):
        # One loop owns both sockets, so messages can never interleave and a
        # click made out of turn is dropped instead of being played later.
        current_player = 1
        self.broadcast(current_player)
        while True:
            readable, _, _ = select.select(self.clients, [], [])
            for conn in readable:
                player = self.clients.index(conn) + 1
                data = conn.recv(1)
                if not data:
                    print(f"Player {player} disconnected")
                    return

                column = data[0]
                if player != current_player or not 1 <= column <= bd.COLUMNS \
                        or not bd.is_valid_column(self.board_array, column):
                    continue

                bd.place_piece(self.board_array, player, column)
                current_player = 3 - player
                if bd.winning_move(self.board_array, player):
                    self.broadcast(current_player, winner=player)
                    return
                if all(self.board_array[0] != bd.EMPTY):
                    self.broadcast(current_player, winner=0)
                    return
                self.broadcast(current_player)

    def broadcast(self, current_player, winner=None):
        payload = pickle.dumps({'board': self.board_array, 'player': current_player, 'winner': winner})
        for conn in self.clients:
            conn.sendall(len(payload).to_bytes(4, byteorder='big') + payload)
