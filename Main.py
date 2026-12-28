import tkinter as tk
import numpy as np
import sys
import gui
import board
import minmax
import math
import random
import time
import MCTS
from MCTS import Connect4State
import csv
import socket
import pickle
import threading
import queue
import os
import user_management
import game
PLAYER = 1
from server import ConnectFourServer
AI = 2
SQUARESIZE = 100
empty_piece = 0
ROWS = 6
EMPTY = 0

# Set CONNECT4_HOST to the server machine's LAN address to play between two computers
HOST = os.environ.get('CONNECT4_HOST', '127.0.0.1')
PORT = int(os.environ.get('CONNECT4_PORT', '8888'))

number_of_player=0
def start_server_thread():
    server = ConnectFourServer(HOST, PORT)
    server_thread = threading.Thread(target=server.start)
    server_thread.start()
def play_online(gui,username):
    client_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    try:
        client_socket.connect((HOST, PORT))
        number_of_player=4
    except ConnectionRefusedError:
        start_server_thread()
        time.sleep(1)  # Wait for the server to start
        client_socket.connect((HOST, PORT))
        number_of_player=3

        

    receive_queue = queue.Queue()

    def receive_data():
        try:
            while True:
                size_bytes = client_socket.recv(4)
                if not size_bytes:
                    break
                size = int.from_bytes(size_bytes, byteorder='big')
                data_bytes = client_socket.recv(size)
                data = pickle.loads(data_bytes)
                receive_queue.put(data)
                
        except ConnectionResetError:
            pass
        finally:
            client_socket.close()

    def send_column(column):
        try:
            column_bytes = column.to_bytes(1, byteorder='big')
            client_socket.sendall(column_bytes)
        except OSError:
            pass

    def process_received_data():
        while not receive_queue.empty():
            data = receive_queue.get()
            gui.update_board(data['board'])
            if 'winner' in data:
                if data['winner'] == 1:
                    gui.show_game_over(3, play_again,number_of_player)
                elif data['winner'] == 2:
                    gui.show_game_over(4, play_again,number_of_player)
                elif data['winner'] == 0:
                    gui.show_game_over(0, play_again)
            elif data['player'] == 0:
                print("Waiting for opponent's move...")
            else:
                print("Your turn!")
        gui.master.after(100, process_received_data)

    receive_thread = threading.Thread(target=receive_data)
    receive_thread.start()
    process_received_data()

    while True:
        move = gui.get_player_move()
        if move is None:
            break
        send_column(move)

    receive_thread.join()


def play_again():
    main()
def main():
    
    global game_screen
    users = user_management.load_users()

    # Create the login screen
    login_screen = tk.Tk()
    login_screen.title("Connect Four - Login")
    login_gui = gui.LoginGUI(login_screen, users)
    login_screen.mainloop()

    username = login_gui.authenticate()

    if username is None:
        # Login was unsuccessful, exit the program
        return

    # Create the menu screen
    menu_screen = tk.Tk()
    menu_screen.title("Connect Four - Menu")
    menu_gui = gui.MenuGUI(menu_screen, username, users)    
    choice = menu_gui.get_choice()
    users = user_management.load_users()
    if choice == "online":
        # Create the game board screen for online play
        game_screen = tk.Toplevel()
        game_screen.title("Connect Four - Online")
        game_gui = gui.ConnectFourGUI(game_screen)
        play_online(game_gui,username)
        game_screen.mainloop()
    else:
        # Create the bot choice screen
        bot_choice_screen = tk.Toplevel()
        bot_choice_screen.title("Connect Four - Choose Bot")
        game_gui = gui.ConnectFourGUI(None)
        bot_choice = game_gui.get_bot_choice(bot_choice_screen)
        bot_choice_screen.destroy()

        # Create the difficulty choice screenf
        difficulty_choice_screen = tk.Toplevel()
        difficulty_choice_screen.title("Connect Four - Choose Difficulty")
        difficulty_choice = game_gui.get_difficulty_choice(difficulty_choice_screen)
        difficulty_choice_screen.destroy()

        # Create the game board screen
        game_screen = tk.Toplevel()
        game_screen.title("Connect Four")
        game_gui.set_master(game_screen)

        board_array = board.create_board()
        game_gui.board_array = board_array  # Add this line

        # Start the game
        game_instance = game.Game()
        player_instance = user_management.Player(username, users[username]['password'], users[username]['wins'], users[username]['losses'], users[username]['rating'], users[username]['money'], users[username]['friends'])

        game_instance.play(game_gui, bot_choice, difficulty_choice, player_instance.username, {player_instance.username: player_instance.__dict__})
        game_screen.mainloop()

if __name__ == "__main__":
    main() 
