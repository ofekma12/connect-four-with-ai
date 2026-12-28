import csv
import bcrypt
import os 
import time
from cryptography.fernet import Fernet


LOGIN_ATTEMPTS_LIMIT = 3
LOGIN_ATTEMPTS_TIMEOUT = 60  # in seconds
login_attempts = {}
script_dir = os.path.dirname(os.path.abspath(__file__))

class Player:
    def __init__(self, username, password, wins=0, losses=0, rating=1500, money=1000, friends=None):
        self.username = username
        self.password = password
        self.wins = wins
        self.losses = losses
        self.rating = rating
        self.money = money
        self.friends = friends if friends else []

    def update_rating(self, result):
        if result == "win":
            self.wins += 1
        else:
            self.losses += 1
        self.rating = calculate_rating(self.wins, self.losses)

    def update_money(self, amount):
        self.money += amount


LOGIN_ATTEMPTS_LIMIT = 3
LOGIN_ATTEMPTS_TIMEOUT = 60  # in seconds
login_attempts = {}
def load_encryption_key():
    key_path = os.path.join(script_dir, "encryption_key.key")
    if not os.path.exists(key_path):  # first run: create a local key, never commit it
        with open(key_path, "wb") as key_file:
            key_file.write(Fernet.generate_key())
    with open(key_path, "rb") as key_file:
        key = key_file.read()
    return key
encryption_key = load_encryption_key()
fernet = Fernet(encryption_key)

def load_users():
    users = {}
    try:
        file_path = os.path.join(script_dir, "users.csv")
        with open(file_path, "r") as file:
            reader = csv.DictReader(file)
            for row in reader:
                username = row['username']
                row['wins'] = int(row['wins']) if row['wins'] else 0
                row['losses'] = int(row['losses']) if row['losses'] else 0
                row['friends'] = row['friends'].split(',') if row['friends'] else []
                row['friend_requests'] = row['friend_requests'].split(',') if row['friend_requests'] else []
                row['invitations'] = row['invitations'].split(',') if row['invitations'] else []
                users[username] = row
    except FileNotFoundError:
        pass
    return users
def join_names(value):
    # rows read back from the CSV hold a plain string, in-memory users hold a list
    return value if isinstance(value, str) else ','.join(value or [])

def save_users(users):
    file_path = os.path.join(script_dir, "users.csv")

    # Read existing users from the CSV file
    existing_users = {}
    try:
        with open(file_path, "r") as file:
            reader = csv.DictReader(file)
            for row in reader:
                username = row['username']
                existing_users[username] = row
    except FileNotFoundError:
        pass

    # Update existing users with new data
    for username, user_data in users.items():
        if username in existing_users:
            existing_users[username].update(user_data)
        else:
            existing_users[username] = user_data

    # Write all users back to the CSV file
    with open(file_path, "w", newline="") as file:
        fieldnames = ['username', 'password', 'wins', 'losses', 'rating', 'money', 'friends', 'friend_requests', 'bio', 'invitations']
        writer = csv.DictWriter(file, fieldnames=fieldnames)
        writer.writeheader()

        for user_data in existing_users.values():
            user_data = dict(user_data)  # keep the lists of the in-memory users intact
            user_data['friends'] = join_names(user_data.get('friends'))
            user_data['friend_requests'] = join_names(user_data.get('friend_requests'))
            user_data['invitations'] = join_names(user_data.get('invitations'))
            writer.writerow(user_data)

def hash_password(password):
    return bcrypt.hashpw(password.encode('utf-8'), bcrypt.gensalt()).decode('utf-8')

def check_password(password, hashed_password):
    return bcrypt.checkpw(password.encode('utf-8'),fernet.decrypt(hashed_password.encode('utf-8')))

def authenticate_user(username, password, users):
    if username in users and check_password(password, users[username]['password']):
        login_attempts.pop(username, None)
        return True
    else:
        if username not in login_attempts:
            login_attempts[username] = {'count': 0, 'last_attempt': 0}
        current_time = time.time()
        if current_time - login_attempts[username]['last_attempt'] > LOGIN_ATTEMPTS_TIMEOUT:
            login_attempts[username]['count'] = 0
        login_attempts[username]['count'] += 1
        login_attempts[username]['last_attempt'] = current_time
        if login_attempts[username]['count'] >= LOGIN_ATTEMPTS_LIMIT:
            raise Exception("Too many failed login attempts. Please try again later.")
        return False

def register_user(username, password, users):
    if username in users:
        return False
    else:
        hashed_password = hash_password(password)
        hashed_password=fernet.encrypt(hashed_password.encode()).decode()
        user_data = {
            'username': username,
            'password': hashed_password,
            'wins': 0,
            'losses': 0,
            'rating': 1500,
            'money': 1000,
            'friends': [],
            'friend_requests': [],
            'bio': None,
            'invitations': []
        }
        users[username] = user_data
        save_users(users)
        return True

def calculate_rating(wins, losses):
    total_games = wins + losses
    if total_games == 0:
        return 1500
    win_ratio = wins / total_games
    return int(1000 + 1000 * win_ratio)

def update_player_stats(username, result, users):
    if result == "win":
        users[username]['wins'] += 1
    elif result == "loss":
        users[username]['losses'] += 1
    users[username]['games_played'] = users[username]['wins'] + users[username]['losses']
    users[username]['win_ratio'] = users[username]['wins'] / users[username]['games_played'] if users[username]['games_played'] > 0 else 0
    users[username]['rating'] = calculate_rating(users[username]['wins'], users[username]['losses'])
    save_users(users)

def send_friend_request(sender, recipient, users):
    if recipient in users and sender not in users[recipient]['friends'] and recipient not in users[sender]['friends']:
        users[recipient]['friend_requests'].append(sender)
        save_users(users)
        return True
    return False

def accept_friend_request(username, friend_username, users):
    if friend_username in users[username]['friend_requests']:
        users[username]['friends'].append(friend_username)
        users[username]['friend_requests'].remove(friend_username)
        users[friend_username]['friends'].append(username)
        save_users(users)
        return True
    return False

def reject_friend_request(username, friend_username, users):
    if friend_username in users[username]['friend_requests']:
        users[username]['friend_requests'].remove(friend_username)
        save_users(users)
        return True
    return False

def send_invitation(sender, recipient, users):
    if recipient in users[sender]['friends'] and recipient not in users[sender]['invitations']:
        users[recipient]['invitations'].append(sender)
        save_users(users)
        return True
    return False

def accept_invitation(username, inviter, users):
    if inviter in users[username]['invitations']:
        users[username]['invitations'].remove(inviter)
        save_users(users)
        return True
    return False

def decline_invitation(username, inviter, users):
    if inviter in users[username]['invitations']:
        users[username]['invitations'].remove(inviter)
        save_users(users)
        return True
    return False  
