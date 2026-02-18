import numpy as np
import os
import time
from colorama import Fore, init

init(autoreset=True)

ROWS = 6
COLS = 7
PLAYER1 = 1
PLAYER2 = 2
EMPTY = 0

def create_board():
    return np.zeros((ROWS, COLS), dtype=int)

def print_board(board):
    os.system('cls' if os.name == 'nt' else 'clear')
    print("\n🔵🔴 Welcome to Connect Four 🔴🔵\n")
    print("  ".join(map(str, range(1, COLS+1))))
    for row in board:
        for cell in row:
            if cell == PLAYER1:
                print(Fore.RED + 'O', end='  ')
            elif cell == PLAYER2:
                print(Fore.YELLOW + 'O', end='  ')
            else:
                print('.', end='  ')
        print()
    print()

def is_valid_location(board, col):
    return board[0][col] == 0

def get_next_open_row(board, col):
    for r in range(ROWS-1, -1, -1):
        if board[r][col] == 0:
            return r
    return -1

def drop_piece(board, row, col, piece):
    board[row][col] = piece

def winning_move(board, piece):
    # Check horizontal
    for c in range(COLS-3):
        for r in range(ROWS):
            if all(board[r][c+i] == piece for i in range(4)):
                return True

    # Check vertical
    for c in range(COLS):
        for r in range(ROWS-3):
            if all(board[r+i][c] == piece for i in range(4)):
                return True

    # Check positively sloped diagonals
    for c in range(COLS-3):
        for r in range(ROWS-3):
            if all(board[r+i][c+i] == piece for i in range(4)):
                return True

    # Check negatively sloped diagonals
    for c in range(COLS-3):
        for r in range(3, ROWS):
            if all(board[r-i][c+i] == piece for i in range(4)):
                return True
    return False

def is_draw(board):
    return all(board[0][c] != 0 for c in range(COLS))

def welcome_message():
    print(Fore.CYAN + "\n🎮 Connect Four - Python Edition")
    print(Fore.GREEN + "Developed for InternPe by Kumuthavalli 🌟")
    print(Fore.MAGENTA + "Let's start the game!\n")
    time.sleep(2)

def play_game():
    welcome_message()
    board = create_board()
    game_over = False
    turn = 0

    while not game_over:
        print_board(board)
        player = PLAYER1 if turn % 2 == 0 else PLAYER2
        piece_color = "Red" if player == PLAYER1 else "Yellow"

        try:
            col = int(input(f"Player {player} ({piece_color}) ➤ Choose a column (1-{COLS}): ")) - 1
            if col < 0 or col >= COLS:
                print(Fore.LIGHTRED_EX + "⚠ Invalid column. Try again.")
                continue
        except ValueError:
            print(Fore.LIGHTRED_EX + "⚠ Please enter a number.")
            continue

        if is_valid_location(board, col):
            row = get_next_open_row(board, col)
            drop_piece(board, row, col, player)

            if winning_move(board, player):
                print_board(board)
                winner = Fore.RED + "Player 1 (Red)" if player == PLAYER1 else Fore.YELLOW + "Player 2 (Yellow)"
                print(Fore.CYAN + f"\n🏆 {winner} wins! Congratulations! 🎉\n")
                game_over = True

            elif is_draw(board):
                print_board(board)
                print(Fore.LIGHTBLUE_EX + "\n🤝 It's a draw! Well played both!\n")
                game_over = True
            else:
                turn += 1
        else:
            print(Fore.LIGHTRED_EX + "⚠ Column full. Try another.")

if __name__ =="__main__":
    play_game()