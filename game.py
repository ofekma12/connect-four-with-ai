import numpy as np
import time
from minmax import MinimaxBot
from MCTS import MCTSBot, Connect4State
import user_management
from Main import play_again
import board as bd
import socket 
import pickle
import random
ROW_COUNT = 6
COLUMN_COUNT = 7
MAX_SPACE_TO_WIN = 3

class Game:
    def __init__(self, rows=6, columns=7, winning_length=4):
        self.rows = rows
        self.columns = columns
        self.winning_length = winning_length
        self.board = bd.create_board()
        self.current_player = 1
    
    def make_move(self, column):
        if not self.is_valid_move(column):
            return False
        row = self.get_next_open_row(column)
        self.board[row][column] = self.current_player
        self.current_player = 3 - self.current_player
        return True

    def is_valid_move(self, column):
        return self.board[0][column] == 0

    def get_next_open_row(self, column):
        for row in reversed(range(self.rows)):
            if self.board[row][column] == 0:
                return row
        return None

    def is_draw(self):
        return not self.is_game_over() and all(self.board[0][c] != 0 for c in range(self.columns))

    def is_game_over(self):
        return Game.winning_move(self.board, 3 - self.current_player)

    def play(self, gui, ai_type, difficulty, username, users):
        total_moves = 0
        minimax_times = []
        mcts_times = []
        gui.update_board(self.board)

        if username in users:
            gui.update_money_label(users[username]['money'])
        else:
            print(f"User {username} not found in the users dictionary.")
            return

        while True:
            while not self.is_game_over() and not self.is_draw():
                total_moves += 1
                if self.current_player == 1:
                    col = gui.get_player_move()
                    if col is None:
                        break
                    self.make_move(col - 1)
                    gui.update_board(self.board)
                    if self.is_game_over():
                        gui.show_game_over(1, lambda: None)
                        break
                else:
                    initial_time = time.time()
                    if ai_type == "minimax":
                        depth = difficulty + 1
                        bot = MinimaxBot(depth)
                        best_move = bot.get_move(self.board, 2)
                    elif ai_type == "mcts":
                        iterations = 500 * (2 ** difficulty)
                        bot = MCTSBot(iterations)
                        best_move = bot.get_move(self.board, 2)
                    self.make_move(best_move)
                    running_time = time.time() - initial_time
                    if ai_type == "minimax":
                        minimax_times.append(running_time)
                    elif ai_type == "mcts":
                        mcts_times.append(running_time)
                    gui.update_board(self.board)
                    if self.is_game_over():
                        gui.show_game_over(2, lambda: None)
                        break

            if self.is_draw():
                gui.show_game_over(0, lambda: None)

            # Update user's wins, losses, money, and rating
            if username in users:
                if self.is_draw():
                    pass
                elif self.current_player == 2:
                    users[username]['wins'] += 1
                else:
                    users[username]['losses'] += 1

                users[username]['money'] = gui.player_money
                users[username]['rating'] = user_management.calculate_rating(users[username]['wins'], users[username]['losses'])

                user_management.save_users(users)
            else:
                print(f"User {username} not found in the users dictionary.")

            print("Thank you for playing!")
            print("Total number of moves: %s" % total_moves)

            if ai_type == "minimax":
                average_time = sum(minimax_times) / len(minimax_times)
                gui.show_stats(average_time, 0, total_moves)
            elif ai_type == "mcts":
                average_time = sum(mcts_times) / len(mcts_times)
                gui.show_stats(0, average_time, total_moves)

            if not gui.new_game(ai_type, difficulty):
                break

            self.board = bd.create_board()
            self.current_player = 1
            total_moves = 0
            minimax_times = []
            mcts_times = []
            gui.update_board(self.board)        
    @staticmethod
    def winning_move(board, player):
        # Horizontal win
        for col in range(COLUMN_COUNT - MAX_SPACE_TO_WIN):
            for row in range(ROW_COUNT):
                if board[row][col] == player and board[row][col+1] == player and \
                        board[row][col+2] == player and board[row][col+3] == player:
                    return True
        # Vertical win
        for col in range(COLUMN_COUNT):
            for row in range(ROW_COUNT - MAX_SPACE_TO_WIN):
                if board[row][col] == player and board[row+1][col] == player and \
                        board[row+2][col] == player and board[row+3][col] == player:
                    return True
        # Diagonal upwards win
        for col in range(COLUMN_COUNT - MAX_SPACE_TO_WIN):
            for row in range(ROW_COUNT - MAX_SPACE_TO_WIN):
                if board[row][col] == player and board[row+1][col+1] == player and \
                        board[row+2][col+2] == player and board[row+3][col+3] == player:
                    return True
        # Diagonal downwards win
        for col in range(COLUMN_COUNT - MAX_SPACE_TO_WIN):
            for row in range(MAX_SPACE_TO_WIN, ROW_COUNT):
                if board[row][col] == player and board[row-1][col+1] == player and \
                        board[row-2][col+2] == player and board[row-3][col+3] == player:
                    return True
        return False
    def play_invited_game(self, gui, player1, player2, users):
        gui.update_board(self.board)
        gui.update_player_info(player1.username, player1.rating, player1.money, player2.username, player2.rating, player2.money)

        client_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        client_socket.connect(('localhost', 8000))

        while not self.is_game_over():
            current_player = player1 if self.current_player == 1 else player2
            gui.highlight_current_player(current_player.username)

            if current_player == player1:
                col = gui.get_player_move()
                if col is None:
                    break
                self.make_move(col - 1)
                gui.update_board(self.board)
                client_socket.send(pickle.dumps({'type': 'move', 'game_state': self.board}))
                if self.is_game_over():
                    winner = player1 if self.current_player == 2 else player2
                    loser = player2 if self.current_player == 2 else player1
                    user_management.update_player_stats(winner.username, "win", users)
                    user_management.update_player_stats(loser.username, "loss", users)
                    client_socket.send(pickle.dumps({'type': 'game_over', 'winner': winner.username}))
                    gui.show_game_over(winner.username, play_again)
                    break
            else:
                # Wait for the update from the server
                data = client_socket.recv(1024)
                message = pickle.loads(data)
                if message['type'] == 'update_board':
                    self.board = message['game_state']
                    gui.update_board(self.board)
                elif message['type'] == 'game_over':
                    winner = player2 if message['winner'] == player2.username else player1
                    loser = player1 if message['winner'] == player2.username else player2
                    user_management.update_player_stats(winner.username, "win", users)
                    user_management.update_player_stats(loser.username, "loss", users)
                    gui.show_game_over(winner.username, play_again)
                    break

            self.current_player = 3 - self.current_player

        user_management.save_users(users)
        client_socket.close()

    def wait_for_move(self, player_username):
        # TODO: Implement the logic to receive the move from the server for the invited player
        # This can be done using sockets or any other communication mechanism
        # For now, let's assume the move is randomly generated
        valid_moves = [col for col in range(7) if self.is_valid_move(col)]
        if valid_moves:
            return random.choice(valid_moves)
        return None

    
