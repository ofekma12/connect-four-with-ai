import numpy as np
EMPTY=0
ROW_COUNT = 6
COLUMN_COUNT = 7
empty_piece = 0  # Represent empty spaces with 0
ROWS = 6
COLUMNS = 7
def create_board():
    return np.zeros((ROWS, COLUMNS), np.int8)

def drop_piece(board, row, col, piece):
    board[row, col] = piece
    
def is_valid_column(board, column):
    return board[0][column - 1] == empty_piece

def get_next_open_row(board, col):
    for r in reversed( range(ROW_COUNT)):
        if board[r, col-1] == empty_piece:
            return ROW_COUNT-r-2
    return None

def print_board(board):
    print(np.flip(board, 0))  # Flip the board to print with the bottom row first


def place_piece(board_array, player, column):
    index = column - 1
    for row in reversed(range(ROWS)):
        if board_array[row][index] == EMPTY:
            board_array[row][index] = player
            return

MAX_SPACE_TO_WIN=3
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


