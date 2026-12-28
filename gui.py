import tkinter as tk
from tkinter import ttk
import numpy as np
import csv
from minmax import MinimaxBot
from MCTS import MCTSBot, Connect4State
import user_management
from tkinter import simpledialog

PLAYER = 1
AI = 2

bot_info = {
    'Basic Bot': {'cost': 100, 'bot': MinimaxBot, 'depth': 2},
    'Advanced Bot': {'cost': 500, 'bot': MinimaxBot, 'depth': 4},
    'Expert Bot': {'cost': 1000, 'bot': MCTSBot, 'iterations': 1000}
}
import tkinter as tk
from tkinter import messagebox
import re

def validate_username(username):
    pattern = re.compile("^[a-zA-Z0-9_]{3,20}$")
    return bool(pattern.match(username))

def validate_password(password):
    pattern = re.compile(r"^(?=.*[a-z])(?=.*[A-Z])(?=.*\d)(?=.*[@$!%*?&])[A-Za-z\d@$!%*?&]{8,}$")
    return bool(pattern.match(password))

class LoginGUI:
    def __init__(self, master, users):
        self.master = master
        self.users = users
        self.create_widgets()
        

    def create_widgets(self):
        self.master.geometry("800x600")  # Set a fixed size for the login screen
        self.master.eval('tk::PlaceWindow . center')  # Center the login screen
        
        self.master.configure(bg="#1E1E1E")
        
        title_label = ttk.Label(self.master, text="Connect Four Login", font=("Helvetica", 48, "bold"), foreground="#FFA500", background="#1E1E1E")
        title_label.pack(pady=60)

        frame = ttk.Frame(self.master, style="Card.TFrame")
        frame.pack(pady=40)

        username_label = ttk.Label(frame, text="Username:", font=("Helvetica", 24), foreground="#FFFFFF", background="#2D2D2D")
        username_label.grid(row=0, column=0, padx=40, pady=40, sticky="e")
        self.username_entry = ttk.Entry(frame, font=("Helvetica", 24), width=40, style="EntryStyle.TEntry")
        self.username_entry.grid(row=0, column=1, padx=40, pady=40)

        password_label = ttk.Label(frame, text="Password:", font=("Helvetica", 24), foreground="#FFFFFF", background="#2D2D2D")
        password_label.grid(row=1, column=0, padx=40, pady=40, sticky="e")
        self.password_entry = ttk.Entry(frame, show="*", font=("Helvetica", 24), width=40, style="EntryStyle.TEntry")
        self.password_entry.grid(row=1, column=1, padx=40, pady=40)

        button_frame = ttk.Frame(self.master, style="Card.TFrame")
        button_frame.pack(pady=40)
        self.master.configure(bg="#1E1E1E")
        
        login_button = ttk.Button(button_frame, text="Login", command=self.authenticate, style="LoginButton.TButton")
        login_button.pack(side="left", padx=40)

        register_button = ttk.Button(button_frame, text="Register", command=self.register, style="RegisterButton.TButton")
        register_button.pack(side="left", padx=40)

        style = ttk.Style()
        style.configure("Card.TFrame", background="#2D2D2D", borderwidth=0, relief="solid")
        style.configure("LoginButton.TButton", font=("Helvetica", 24, "bold"), background="red", foreground="green", padding=40, borderwidth=0, relief="solid")
        style.configure("RegisterButton.TButton", font=("Helvetica", 24, "bold"), background="red", foreground="green", padding=40, borderwidth=0, relief="solid")
        style.configure("EntryStyle.TEntry", padding=40, font=("Helvetica", 24))

        self.master.bind("<Return>", self.authenticate)
        self.master.protocol("WM_DELETE_WINDOW", self.on_close)  # Handle window close event

    def on_close(self):
        self.master.quit()
        self.master.destroy()

    def authenticate(self, event=None):
        username = self.username_entry.get()
        password = self.password_entry.get()
        if not username or not password:
            self.show_error("Please enter both username and password.")
            return None
        if user_management.authenticate_user(username, password, self.users):
            self.master.quit()  # Exit the event loop
            return username
        else:
            self.show_error("Invalid username or password.")
            return None

    def register(self):
        username = self.username_entry.get().strip()
        password = self.password_entry.get().strip()

        if not validate_username(username):
            messagebox.showerror("Invalid Username", "Username must be 3-20 characters long and contain only letters, numbers, and underscores.")
            return

        if not validate_password(password):
            messagebox.showerror("Invalid Password", "Password must be at least 8 characters long and contain at least one uppercase letter, one lowercase letter, one digit, and one special character.")
            return

        if user_management.register_user(username, password, self.users):
            messagebox.showinfo("Success", "Registration successful!")
        else:
            messagebox.showerror("Error", "Username already exists.")

    def show_error(self, message):
        error_window = tk.Toplevel(self.master)
        error_window.title("Error")
        error_window.geometry("300x100")

        # Calculate the center coordinates of the screen
        screen_width = error_window.winfo_screenwidth()
        screen_height = error_window.winfo_screenheight()
        x = (screen_width // 2) - (300 // 2)
        y = (screen_height // 2) - (100 // 2)
        error_window.geometry(f"+{x}+{y}")

        error_window.configure(bg="#1E1E1E")

        error_label = ttk.Label(error_window, text=message, font=("Helvetica", 12), foreground="#FF0000", background="#1E1E1E")
        error_label.pack(pady=20)

    def show_success(self, message):
        success_window = tk.Toplevel(self.master)
        success_window.title("Success")
        success_window.geometry("300x100")

        # Calculate the center coordinates of the screen
        screen_width = success_window.winfo_screenwidth()
        screen_height = success_window.winfo_screenheight()
        x = (screen_width // 2) - (300 // 2)
        y = (screen_height // 2) - (100 // 2)
        success_window.geometry(f"+{x}+{y}")

        success_window.configure(bg="#1E1E1E")

        success_label = ttk.Label(success_window, text=message, font=("Helvetica", 12), foreground="#00FF00", background="#1E1E1E")
        success_label.pack(pady=20)
import tkinter as tk
from tkinter import ttk
from tkinter import messagebox
import user_management

class FriendsGUI:
    def __init__(self, master, username, users):
        self.master = master
        self.username = username
        self.users = users
        self.create_widgets()

    def create_widgets(self):
        self.master.geometry("800x600")
        self.master.configure(bg="#1E1E1E")

        title_label = ttk.Label(self.master, text="Friends", font=("Helvetica", 36, "bold"), foreground="#FFA500", background="#1E1E1E")
        title_label.pack(pady=20)

        friend_frame = ttk.Frame(self.master)
        friend_frame.pack(pady=10)

        friend_label = ttk.Label(friend_frame, text="Friends:", font=("Helvetica", 18), foreground="#FFFFFF", background="#1E1E1E")
        friend_label.pack(side="left")

        self.friend_list = tk.Listbox(friend_frame, font=("Helvetica", 18), bg="#2D2D2D", fg="#FFFFFF", selectbackground="#FFA500", selectforeground="#FFFFFF")
        self.friend_list.pack(side="left", padx=20)

        request_frame = ttk.Frame(self.master)
        request_frame.pack(pady=10)

        request_label = ttk.Label(request_frame, text="Friend Requests:", font=("Helvetica", 18), foreground="#FFFFFF", background="#1E1E1E")
        request_label.pack(side="left")

        self.request_list = tk.Listbox(request_frame, font=("Helvetica", 18), bg="#2D2D2D", fg="#FFFFFF", selectbackground="#FFA500", selectforeground="#FFFFFF")
        self.request_list.pack(side="left", padx=20)

        self.populate_friend_list()
        self.populate_request_list()

        button_frame = ttk.Frame(self.master)
        button_frame.pack(pady=20)

        accept_request_button = ttk.Button(button_frame, text="Accept Request", command=self.accept_request, style="FriendButton.TButton")
        accept_request_button.pack(side="left", padx=10)

        add_friend_button = ttk.Button(button_frame, text="Add Friend", command=self.add_friend, style="FriendButton.TButton")
        add_friend_button.pack(side="left", padx=10)

        remove_friend_button = ttk.Button(button_frame, text="Remove Friend", command=self.remove_friend, style="FriendButton.TButton")
        remove_friend_button.pack(side="left", padx=10)

        back_button = ttk.Button(button_frame, text="Back", command=self.master.destroy, style="FriendButton.TButton")
        back_button.pack(side="right", padx=10)

        style = ttk.Style()
        style.configure("FriendButton.TButton", font=("Helvetica", 18, "bold"), background="#FFA500", foreground="#FFFFFF", padding=10, borderwidth=0, relief="solid")

    def populate_friend_list(self):
        self.friend_list.delete(0, tk.END)
        for friend in self.users[self.username].get('friends', []):
            self.friend_list.insert(tk.END, friend)

    def populate_request_list(self):
        self.request_list.delete(0, tk.END)
        for request in self.users[self.username].get('friend_requests', []):
            self.request_list.insert(tk.END, request)

    def add_friend(self):
        friend_username = tk.simpledialog.askstring("Add Friend", "Enter the username of the friend you want to add:")
        if friend_username:
            if friend_username == self.username:
                messagebox.showerror("Error", "You cannot add yourself as a friend.")
            elif friend_username not in self.users:
                messagebox.showerror("Error", "User not found.")
            else:
                print(f"Sending friend request from {self.username} to {friend_username}")  # Debugging statement
                if user_management.send_friend_request(self.username, friend_username, self.users):
                    print(f"Friend request from {self.username} to {friend_username} sent successfully")  # Debugging statement
                    messagebox.showinfo("Success", f"Friend request sent to {friend_username}")
                    self.populate_request_list()  # Refresh the friend request list
                else:
                    print(f"Failed to send friend request from {self.username} to {friend_username}")  # Debugging statement
                    messagebox.showerror("Error", "Failed to send friend request")

    def remove_friend(self):
        selected_friend = self.friend_list.get(tk.ACTIVE)
        if selected_friend:
            confirmation = messagebox.askyesno("Remove Friend", f"Are you sure you want to remove {selected_friend} from your friends?")
            if confirmation:
                self.users[self.username]['friends'].remove(selected_friend)
                self.users[selected_friend]['friends'].remove(self.username)
                user_management.save_users(self.users)
                self.populate_friend_list()
                messagebox.showinfo("Success", f"{selected_friend} has been removed from your friends")

    def accept_request(self):
        selected_request = self.request_list.get(tk.ACTIVE)
        if selected_request:
            if user_management.accept_friend_request(self.username, selected_request, self.users):
                messagebox.showinfo("Success", f"Friend request from {selected_request} accepted")
                self.populate_friend_list()
                self.populate_request_list()
            else:
                messagebox.showerror("Error", "Failed to accept friend request")
class ConnectFourGUI:
    def __init__(self, master):
        self.master = master
        self.board_buttons = []
        self.player_score = 0
        self.ai_score = 0
        self.player_money = 0
        self.money_label = None
        self.advice_button = None
        self.board_array = None

        if master is not None:
            master.geometry("600x500")
            screen_width = master.winfo_screenwidth()
            screen_height = master.winfo_screenheight()
            x = (screen_width // 2) - (800 // 2)
            y = (screen_height // 2) - (600 // 2)
            master.geometry(f"+{x}+{y}")
            style = ttk.Style()
            style.configure("Red.TButton", background="red", foreground="black", font=("Helvetica", 24), padding=20, relief="raised", borderwidth=2, focuscolor="darkred", focusthickness=3)
            style.configure("Yellow.TButton", background="yellow", foreground="black", font=("Helvetica", 24), padding=20, relief="raised", borderwidth=2, focuscolor="gold", focusthickness=3)
            style.configure("Gray.TButton", background="lightgray", foreground="black", font=("Helvetica", 24), padding=20, relief="raised", borderwidth=2, focuscolor="darkgray", focusthickness=3)
            self.create_widgets()
            master.protocol("WM_DELETE_WINDOW", self.on_close)

    def on_close(self):
        self.master.quit()
        self.master.destroy()

    def set_master(self, master):
        self.master = master
        self.create_widgets()

    def create_widgets(self):
        self.master.configure(bg="#1E1E1E")

        title_label = ttk.Label(self.master, text="Connect Four", font=("Helvetica", 36, "bold"), foreground='black', background="#1E1E1E")
        title_label.pack(pady=20)

        board_frame = ttk.Frame(self.master, style="Card.TFrame")
        board_frame.pack(pady=40)

        self.board_buttons = []
        for r in range(6):
            row = []
            for c in range(7):
                button = ttk.Button(board_frame, text="", width=4, command=lambda col=c: self.on_button_click(col), style="Slot.TButton")
                button.grid(row=r, column=c, padx=5, pady=5)
                row.append(button)
            self.board_buttons.append(row)

        scoreboard_frame = ttk.Frame(self.master, style="Card.TFrame")
        scoreboard_frame.pack(pady=20)

        self.player_score_label = ttk.Label(scoreboard_frame, text="Player: 0", font=("Helvetica", 18), foreground='black', background="#1A4D6E")
        self.player_score_label.pack(side="left", padx=20)

        self.ai_score_label = ttk.Label(scoreboard_frame, text="AI: 0", font=("Helvetica", 18), foreground='black', background="#1A4D6E")
        self.ai_score_label.pack(side="left")

        self.money_label = ttk.Label(scoreboard_frame, text=f"Money: ${self.player_money}", font=("Helvetica", 18), foreground='black', background="#1A4D6E")
        self.money_label.pack(side="left", padx=20)

        control_frame = ttk.Frame(self.master, style="Card.TFrame")
        control_frame.pack(pady=40)

        self.new_game_button = ttk.Button(control_frame, text="New Game", command=self.new_game, style="ControlButton.TButton")
        self.new_game_button.pack(side="left", padx=20)

        self.advice_button = ttk.Button(control_frame, text="Get Advice", command=self.get_advice, style="ControlButton.TButton")
        self.advice_button.pack(side="left", padx=20)

        self.quit_button = ttk.Button(control_frame, text="Quit", command=self.on_close, style="ControlButton.TButton")
        self.quit_button.pack(side="left", padx=20)

        style = ttk.Style()
        style.configure("Card.TFrame", background="#1A4D6E", borderwidth=2, relief="groove")
        style.configure("ControlButton.TButton", font=("Helvetica", 18, "bold"), background="#FFA500", foreground='black', padding=10, borderwidth=2, relief="raised", focuscolor="#FF8C00", focusthickness=3)

    def on_button_click(self, col):
        self.player_move = col + 1

    def get_player_move(self):
        self.player_move = None
        while self.player_move is None:
            self.master.update()
        return self.player_move

    def new_game(self, ai_type, difficulty):
        self.ai_type = ai_type
        self.difficulty = difficulty
        return True



    def update_board(self, board):
        self.board_array = board
        for r in range(6):
            for c in range(7):
                if board[r][c] == 1:
                    self.board_buttons[r][c].configure(text="X", style="Red.TButton")
                elif board[r][c] == 2:
                    self.board_buttons[r][c].configure(text="O", style="Yellow.TButton")
                else:
                    self.board_buttons[r][c].configure(text="", style="Gray.TButton")

    def update_scoreboard(self, player_score, ai_score):
        self.player_score_label.configure(text=f"Player: {player_score}")
        self.ai_score_label.configure(text=f"AI: {ai_score}")

    def show_game_over(self, winner, play_again_func,number_of_player=-2):
        message = ""
        if winner == 1:
            message = "Player wins!"
            self.player_score += 1
        elif winner == 2:
            message = "AI wins!"
            self.ai_score += 1
        elif winner == 0:
            message = "It's a tie!"
        elif winner == number_of_player:
            message = "you win "
            self.ai_score += 1
        elif winner-1 != number_of_player or winner+1 != number_of_player:
            message = "you lose"
            self.ai_score += 1
        else:
            message = "It's a tie!"

        self.update_scoreboard(self.player_score, self.ai_score)

        game_over_window = tk.Toplevel(self.master)
        game_over_window.title("Game Over")
        game_over_window.geometry("400x200")
        screen_width = game_over_window.winfo_screenwidth()
        screen_height = game_over_window.winfo_screenheight()
        x = (screen_width // 2) - (400 // 2)
        y = (screen_height // 2) - (200 // 2)
        game_over_window.geometry(f"+{x}+{y}")
        game_over_window.configure(bg="#1E1E1E")

        game_over_label = ttk.Label(game_over_window, text=message, font=("Helvetica", 24, "bold"), foreground="#FFA500", background="#1E1E1E")
        game_over_label.pack(pady=40)

        ok_button = ttk.Button(game_over_window, text="OK", command=lambda: [game_over_window.destroy(), play_again_func()], style="OkButton.TButton")
        ok_button.pack(pady=20)

        style = ttk.Style()
        style.configure("OkButton.TButton", font=("Helvetica", 18, "bold"), background="#FFA500", foreground="#FFFFFF", padding=10, borderwidth=0, relief="solid")

    def show_stats(self, minimax_time, mcts_time, total_moves):
        stats_window = tk.Toplevel(self.master)
        stats_window.title("Game Statistics")
        stats_window.geometry("400x300")
        screen_width = stats_window.winfo_screenwidth()
        screen_height = stats_window.winfo_screenheight()
        x = (screen_width // 2) - (400 // 2)
        y = (screen_height // 2) - (300 // 2)
        stats_window.geometry(f"+{x}+{y}")
        stats_window.configure(bg="#1E1E1E")

        minimax_label = ttk.Label(stats_window, text=f"Minimax Time: {minimax_time:.4f}s", font=("Helvetica", 18), foreground="#FFFFFF", background="#1E1E1E")
        minimax_label.pack(pady=20)

        mcts_label = ttk.Label(stats_window, text=f"MCTS Time: {mcts_time:.4f}s", font=("Helvetica", 18), foreground="#FFFFFF", background="#1E1E1E")
        mcts_label.pack(pady=20)

        moves_label = ttk.Label(stats_window, text=f"Total Moves: {total_moves}", font=("Helvetica", 18), foreground="#FFFFFF", background="#1E1E1E")
        moves_label.pack(pady=20)

        ok_button = ttk.Button(stats_window, text="OK", command=stats_window.destroy, style="OkButton.TButton")
        ok_button.pack(pady=20)

        style = ttk.Style()
        style.configure("OkButton.TButton", font=("Helvetica", 18, "bold"), background="#FFA500", foreground="#FFFFFF", padding=10, borderwidth=0, relief="solid")

    def get_bot_choice(self, master):
        master.geometry("400x400")
        screen_width = master.winfo_screenwidth()
        screen_height = master.winfo_screenheight()
        x = (screen_width // 2) - (400 // 2)
        y = (screen_height // 2) - (400 // 2)
        master.geometry(f"+{x}+{y}")
        master.configure(bg="#1E1E1E")

        title_label = ttk.Label(master, text="Choose Bot", font=("Helvetica", 36, "bold"), foreground="#FFA500", background="#1E1E1E")
        title_label.pack(pady=40)

        frame = ttk.Frame(master, style="Card.TFrame")
        frame.pack(pady=20)

        minimax_button = ttk.Button(frame, text="Minimax AI", command=lambda: self.set_bot_choice("minimax", master), style="BotButton.TButton")
        minimax_button.pack(pady=20)

        mcts_button = ttk.Button(frame, text="MCTS AI", command=lambda: self.set_bot_choice("mcts", master), style="BotButton.TButton")
        mcts_button.pack(pady=20)

        style = ttk.Style()
        style.configure("Card.TFrame", background="#2D2D2D", borderwidth=0, relief="solid")
        style.configure("BotButton.TButton", font=("Helvetica", 24, "bold"), background="#FFA500", foreground="red", padding=20, borderwidth=0, relief="solid")
        master.wait_window()
        return self.bot_choice

    def set_bot_choice(self, choice, window):
        self.bot_choice = choice
        window.destroy()

    def get_difficulty_choice(self, master):
        master.geometry("400x500")
        screen_width = master.winfo_screenwidth()
        screen_height = master.winfo_screenheight()
        x = (screen_width // 2) - (400 // 2)
        y = (screen_height // 2) - (500 // 2)
        master.geometry(f"+{x}+{y}")
        master.configure(bg="#1E1E1E")

        title_label = ttk.Label(master, text="Choose Difficulty", font=("Helvetica", 36, "bold"), foreground="#FFA500", background="#1E1E1E")
        title_label.pack(pady=40)

        frame = ttk.Frame(master, style="Card.TFrame")
        frame.pack(pady=20)

        easy_button = ttk.Button(frame, text="Easy", command=lambda: self.set_difficulty_choice(1, master), style="DifficultyButton.TButton")
        easy_button.pack(pady=10)

        medium_button = ttk.Button(frame, text="Medium", command=lambda: self.set_difficulty_choice(2, master), style="DifficultyButton.TButton")
        medium_button.pack(pady=10)

        hard_button = ttk.Button(frame, text="Hard", command=lambda: self.set_difficulty_choice(3, master), style="DifficultyButton.TButton")
        hard_button.pack(pady=10)

        expert_button = ttk.Button(frame, text="Expert", command=lambda: self.set_difficulty_choice(4, master), style="DifficultyButton.TButton")
        expert_button.pack(pady=10)

        impossible_button = ttk.Button(frame, text="Impossible", command=lambda: self.set_difficulty_choice(5, master), style="DifficultyButton.TButton")
        impossible_button.pack(pady=10)

        style = ttk.Style()
        style.configure("Card.TFrame", background="#2D2D2D", borderwidth=0, relief="solid")
        style.configure("DifficultyButton.TButton", font=("Helvetica", 24, "bold"), background="#FFA500", foreground="blue", padding=20, borderwidth=0, relief="solid")

        master.wait_window()
        return self.difficulty_choice

    def set_difficulty_choice(self, choice, window):
        self.difficulty_choice = choice
        window.destroy()

    def update_money_label(self, money):
        self.player_money = money
        self.money_label.configure(text=f"Money: ${self.player_money}")
    def get_advice(self):
        advice_window = tk.Toplevel(self.master)
        advice_window.title("Get Advice")
        advice_window.geometry("400x400")
        screen_width = advice_window.winfo_screenwidth()
        screen_height = advice_window.winfo_screenheight()
        x = (screen_width // 2) - (400 // 2)
        y = (screen_height // 2) - (400 // 2)
        advice_window.geometry(f"+{x}+{y}")
        advice_window.configure(bg="#1E1E1E")

        for bot_name, bot_data in bot_info.items():
            bot_button = ttk.Button(advice_window, text=f"{bot_name} (Cost: ${bot_data['cost']})", command=lambda bot=bot_name: self.purchase_advice(bot, advice_window), style="BotButton.TButton")
            bot_button.pack(pady=10)

        style = ttk.Style()
        style.configure("BotButton.TButton", font=("Helvetica", 18, "bold"), background="#FFA500", foreground='black', padding=10, borderwidth=0, relief="solid")
    def purchase_advice(self, bot_name, window):
        if int(self.player_money) >= bot_info[bot_name]['cost']:
            self.player_money = int(self.player_money) - bot_info[bot_name]['cost']
            self.update_money_label(self.player_money)
            window.destroy()
            if bot_name == 'Basic Bot' or bot_name == 'Advanced Bot':
                bot = bot_info[bot_name]['bot'](bot_info[bot_name]['depth'])
                advice_move = bot.get_move(self.board_array, PLAYER)
            else:
                bot = bot_info[bot_name]['bot'](bot_info[bot_name]['iterations'])
                advice_move = bot.get_move(self.board_array)

            advice_window = tk.Toplevel(self.master)
            advice_window.title("Advice")
            advice_window.geometry("400x200")
            screen_width = advice_window.winfo_screenwidth()
            screen_height = advice_window.winfo_screenheight()
            x = (screen_width // 2) - (400 // 2)
            y = (screen_height // 2) - (200 // 2)
            advice_window.geometry(f"+{x}+{y}")
            advice_window.configure(bg="#1E1E1E")

            advice_label = ttk.Label(advice_window, text=f"The recommended move is column {advice_move+1}", font=("Helvetica", 18), foreground="#FFFFFF", background="#1E1E1E")
            advice_label.pack(pady=40)

            ok_button = ttk.Button(advice_window, text="OK", command=advice_window.destroy, style="OkButton.TButton")
            ok_button.pack(pady=20)

            style = ttk.Style()
            style.configure("OkButton.TButton", font=("Helvetica", 18, "bold"), background="#FFA500", foreground="#FFFFFF", padding=10, borderwidth=0, relief="solid")
        else:
            insufficient_funds_window = tk.Toplevel(self.master)
            insufficient_funds_window.title("Insufficient Funds")
            insufficient_funds_window.geometry("400x200")
            screen_width = insufficient_funds_window.winfo_screenwidth()
            screen_height = insufficient_funds_window.winfo_screenheight()
            x = (screen_width // 2) - (400 // 2)
            y = (screen_height // 2) - (200 // 2)
            insufficient_funds_window.geometry(f"+{x}+{y}")
            insufficient_funds_window.configure(bg="#1E1E1E")

            insufficient_funds_label = ttk.Label(insufficient_funds_window, text="You don't have enough money for this advice", font=("Helvetica", 18), foreground="#FFFFFF", background="#1E1E1E")
            insufficient_funds_label.pack(pady=40)

            ok_button = ttk.Button(insufficient_funds_window, text="OK", command=insufficient_funds_window.destroy, style="OkButton.TButton")
            ok_button.pack(pady=20)

            style = ttk.Style()
            style.configure("OkButton.TButton", font=("Helvetica", 18, "bold"), background="#FFA500", foreground="#FFFFFF", padding=10, borderwidth=0, relief="solid")
        def update_player_info(self, player1_username, player1_rating, player1_money, player2_username, player2_rating, player2_money):
            self.player1_label.configure(text=f"{player1_username} (Rating: {player1_rating}, Money: ${player1_money})")
            self.player2_label.configure(text=f"{player2_username} (Rating: {player2_rating}, Money: ${player2_money})")

        def highlight_current_player(self, current_player_username):
            if current_player_username == self.player1_label.cget("text").split(" ")[0]:
                self.player1_label.configure(foreground="#FFA500")
                self.player2_label.configure(foreground="#FFFFFF")
            else:
                self.player1_label.configure(foreground="#FFFFFF")
                self.player2_label.configure(foreground="#FFA500")
        def highlight_current_player(self, current_player_username):
            if current_player_username == self.player1_label.cget("text").split(" ")[0]:
                self.player1_label.configure(foreground="#FFA500")
                self.player2_label.configure(foreground="#FFFFFF")
                self.enable_board_buttons()
            else:
                self.player1_label.configure(foreground="#FFFFFF")
                self.player2_label.configure(foreground="#FFA500")
                self.disable_board_buttons()

        def enable_board_buttons(self):
            for row in self.board_buttons:
                for button in row:
                    button.configure(state="normal")

        def disable_board_buttons(self):
            for row in self.board_buttons:
                for button in row:
                    button.configure(state="disabled")
    
class MenuGUI:
    
    def __init__(self, master, username, users):
        self.master = master
        self.username = username
        self.users = users
        self.choice = None
        self.create_widgets()
    def create_widgets(self):
        self.master.geometry("800x600")  # Set a fixed size for the menu screen
        self.master.eval('tk::PlaceWindow . center')  # Center the menu screen
        
        self.master.configure(bg="#1E1E1E")
        
        title_label = tk.Label(self.master, text="Connect Four - Menu", font=("Helvetica", 48, "bold"), foreground="#FFA500", background="#1E1E1E")
        title_label.pack(pady=60)

        frame = ttk.Frame(self.master, style="Card.TFrame")
        frame.pack(pady=40)
        profile_button = ttk.Button(frame, text="Profile", command=self.open_profile_screen, style="MenuButton.TButton")
        profile_button.pack(pady=40)
        online_button = ttk.Button(frame, text="Play Online", command=lambda: self.set_choice("online"), style="MenuButton.TButton")
        online_button.pack(pady=40)
        friends_button = ttk.Button(frame, text="Friends", command=self.open_friends_screen, style="MenuButton.TButton")
        friends_button.pack(pady=40)
        offline_button = ttk.Button(frame, text="Play Offline", command=lambda: self.set_choice("offline"), style="MenuButton.TButton")
        offline_button.pack(pady=40)
        invitations_button = ttk.Button(frame, text="Invitations", command=self.open_invitations_screen, style="MenuButton.TButton")
        invitations_button.pack(pady=40)
        style = ttk.Style()
        style.configure("Card.TFrame", background="#2D2D2D", borderwidth=0, relief="solid")
        style.configure("MenuButton.TButton", font=("Helvetica", 36, "bold"), background="#FFA500", foreground="#FFFFFF", padding=40, borderwidth=0, relief="solid")
        leaderboard_button = ttk.Button(frame, text="Leaderboard", command=self.open_leaderboard_screen, style="MenuButton.TButton")
        leaderboard_button.pack(pady=40)
        self.master.protocol("WM_DELETE_WINDOW", self.on_close)  # Handle window close event
    def open_invitations_screen(self):
        invitations_screen = tk.Toplevel(self.master)
        invitations_screen.title("Connect Four - Invitations")
        invitations_gui = InvitationsGUI(invitations_screen, self.username, self.users)
    def on_close(self):
        self.master.quit()
        self.master.destroy()
    def open_profile_screen(self):
        profile_screen = tk.Toplevel(self.master)
        profile_screen.title("Connect Four - Profile")
        username = self.username
        user_data = {
            'username': self.users[username]['username'],
            'password': self.users[username]['password'],
            'wins': self.users[username]['wins'],
            'losses': self.users[username]['losses'],
            'rating': self.users[username]['rating'],
            'money': self.users[username]['money'],
            'friends': self.users[username]['friends'],
            'friend_requests': self.users[username]['friend_requests'],
            'bio': self.users[username]['bio']
        }
        profile_gui = ProfileGUI(profile_screen, username, user_data)
    def set_choice(self, choice):
            self.choice = choice
            self.master.destroy()

    def get_choice(self):
        self.master.wait_window()
        return self.choice 
    def open_friends_screen(self):
        friends_screen = tk.Toplevel(self.master)
        friends_screen.title("Connect Four - Friends")
        friends_gui = FriendsGUI(friends_screen, self.username, self.users)
    def open_leaderboard_screen(self):
        leaderboard_screen = tk.Toplevel(self.master)
        leaderboard_screen.title("Connect Four - Leaderboard")
        leaderboard_gui = LeaderboardGUI(leaderboard_screen, self.users)
class ProfileGUI:
    def __init__(self, master, username, user_data):
        self.master = master
        self.username = username
        self.user_data = user_data
        self.create_widgets()
    def create_widgets(self):
        self.master.geometry("800x600")
        self.master.configure(bg="#1E1E1E")

        title_label = ttk.Label(self.master, text="Profile", font=("Helvetica", 36, "bold"), foreground="#FFA500", background="#1E1E1E")
        title_label.pack(pady=20)

        profile_frame = ttk.Frame(self.master, style="Card.TFrame")
        profile_frame.pack(pady=40)

        

        # Bio
        bio_label = ttk.Label(profile_frame, text="Bio:", font=("Helvetica", 18), foreground="#FFFFFF", background="#2D2D2D")
        bio_label.pack(pady=10)

        self.bio_text = tk.Text(profile_frame, height=5, width=40, font=("Helvetica", 14), bg="#2D2D2D", fg="#FFFFFF", wrap="word")
        self.bio_text.insert("1.0", self.user_data['bio'] if self.user_data['bio'] else '')
        self.bio_text.pack(pady=10)

        save_bio_button = ttk.Button(profile_frame, text="Save Bio", command=self.save_bio, style="ProfileButton.TButton")
        save_bio_button.pack(pady=10)

        back_button = ttk.Button(self.master, text="Back", command=self.master.destroy, style="MenuButton.TButton")
        back_button.pack(pady=40)

    

    def save_bio(self):
        self.user_data['bio'] = self.bio_text.get("1.0", "end-1c")
        user_management.save_users({self.username: self.user_data})
        messagebox.showinfo("Success", "Bio saved successfully!")
class InvitationsGUI:
    def __init__(self, master, username, users):
        self.master = master
        self.username = username
        self.users = users
        self.create_widgets()

    def create_widgets(self):
        self.master.geometry("800x600")
        self.master.configure(bg="#1E1E1E")

        title_label = ttk.Label(self.master, text="Invitations", font=("Helvetica", 36, "bold"), foreground="#FFA500", background="#1E1E1E")
        title_label.pack(pady=20)

        self.invitation_list = tk.Listbox(self.master, font=("Helvetica", 18), bg="#2D2D2D", fg="#FFFFFF", selectbackground="#FFA500", selectforeground="#FFFFFF")
        self.invitation_list.pack(pady=20)

        self.populate_invitation_list()

        invite_button = ttk.Button(self.master, text="Invite Friend", command=self.invite_friend, style="InvitationButton.TButton")
        invite_button.pack(side="left", padx=20)

        accept_button = ttk.Button(self.master, text="Accept", command=self.accept_invitation, style="InvitationButton.TButton")
        accept_button.pack(side="left", padx=20)

        decline_button = ttk.Button(self.master, text="Decline", command=self.decline_invitation, style="InvitationButton.TButton")
        decline_button.pack(side="left", padx=20)

        back_button = ttk.Button(self.master, text="Back", command=self.master.destroy, style="InvitationButton.TButton")
        back_button.pack(side="right", padx=20)

        style = ttk.Style()
        style.configure("InvitationButton.TButton", font=("Helvetica", 18, "bold"), background="#FFA500", foreground="#FFFFFF", padding=10, borderwidth=0, relief="solid")

    def populate_invitation_list(self):
        self.invitation_list.delete(0, tk.END)
        invitations = self.users[self.username].get('invitations', [])
        for invitation in invitations:
            self.invitation_list.insert(tk.END, invitation)

    def invite_friend(self):
        friend_username = tk.simpledialog.askstring("Invite Friend", "Enter the username of the friend you want to invite:")
        if friend_username:
            if user_management.send_invitation(self.username, friend_username, self.users):
                messagebox.showinfo("Success", f"Invitation sent to {friend_username}")
            else:
                messagebox.showerror("Error", "Failed to send invitation")

    def accept_invitation(self):
        selected_invitation = self.invitation_list.get(tk.ACTIVE)
        if selected_invitation:
            user_management.accept_invitation(self.username, selected_invitation, self.users)
            self.populate_invitation_list()
            messagebox.showinfo("Success", f"Invitation from {selected_invitation} accepted")
            self.start_game(selected_invitation)

    def start_game(self, opponent):
        game_screen = tk.Toplevel(self.master)
        game_screen.title(f"Connect Four - {self.username} vs {opponent}")
        game_gui = gui.ConnectFourGUI(game_screen)
        play_online(game_gui)
        game_screen.mainloop()

    def decline_invitation(self):
        selected_invitation = self.invitation_list.get(tk.ACTIVE)
        if selected_invitation:
            user_management.decline_invitation(self.username, selected_invitation, self.users)
            self.populate_invitation_list()
            messagebox.showinfo("Success", f"Invitation from {selected_invitation} declined")
class LeaderboardGUI:
    def __init__(self, master, users):
        self.master = master
        self.users = users
        self.create_widgets()

    def create_widgets(self):
        self.master.geometry("800x600")
        self.master.configure(bg="#1E1E1E")

        title_label = ttk.Label(self.master, text="Leaderboard", font=("Helvetica", 36, "bold"), foreground="#FFA500", background="#1E1E1E")
        title_label.pack(pady=20)

        leaderboard_frame = ttk.Frame(self.master, style="Card.TFrame")
        leaderboard_frame.pack(pady=40)

        headers = ["Rank", "Username", "Rating", "Wins", "Losses", "Win Ratio"]
        for col, header in enumerate(headers):
            header_label = ttk.Label(leaderboard_frame, text=header, font=("Helvetica", 18, "bold"), foreground="#FFFFFF", background="#2D2D2D")
            header_label.grid(row=0, column=col, padx=10, pady=10, sticky="w")

        sorted_users = sorted(self.users.values(), key=lambda x: x['rating'], reverse=True)
        for row, user in enumerate(sorted_users[:10], start=1):
            rank_label = ttk.Label(leaderboard_frame, text=str(row), font=("Helvetica", 18), foreground="#FFFFFF", background="#2D2D2D")
            rank_label.grid(row=row, column=0, padx=10, pady=5, sticky="w")

            username_label = ttk.Label(leaderboard_frame, text=user['username'], font=("Helvetica", 18), foreground="#FFFFFF", background="#2D2D2D")
            username_label.grid(row=row, column=1, padx=10, pady=5, sticky="w")

            rating_label = ttk.Label(leaderboard_frame, text=str(user['rating']), font=("Helvetica", 18), foreground="#FFFFFF", background="#2D2D2D")
            rating_label.grid(row=row, column=2, padx=10, pady=5, sticky="w")

            wins_label = ttk.Label(leaderboard_frame, text=str(user['wins']), font=("Helvetica", 18), foreground="#FFFFFF", background="#2D2D2D")
            wins_label.grid(row=row, column=3, padx=10, pady=5, sticky="w")

            losses_label = ttk.Label(leaderboard_frame, text=str(user['losses']), font=("Helvetica", 18), foreground="#FFFFFF", background="#2D2D2D")
            losses_label.grid(row=row, column=4, padx=10, pady=5, sticky="w")

            win_ratio = user.get('win_ratio', 0)
            win_ratio_label = ttk.Label(leaderboard_frame, text=f"{win_ratio:.2f}", font=("Helvetica", 18), foreground="#FFFFFF", background="#2D2D2D")
            win_ratio_label.grid(row=row, column=5, padx=10, pady=5, sticky="w")

        back_button = ttk.Button(self.master, text="Back", command=self.master.destroy, style="MenuButton.TButton")
        back_button.pack(pady=40)
