import random

# Board 
def create_board():
    return [" " for _ in range(9)]

def print_board(board):
    print()
    print(board[0] + " | " + board[1] + " | " + board[2])
    print("--+---+--")
    print(board[3] + " | " + board[4] + " | " + board[5])
    print("--+---+--")
    print(board[6] + " | " + board[7] + " | " + board[8])
    print()

#  Game Logic
def check_winner(board, player):
    win_conditions = [
        [0,1,2], [3,4,5], [6,7,8],
        [0,3,6], [1,4,7], [2,5,8],
        [0,4,8], [2,4,6]
    ]
    for condition in win_conditions:
        if all(board[i] == player for i in condition):
            return True
    return False

def is_draw(board):
    return " " not in board

#  AI Logic
def computer_move(board):
    # 1. Try to win
    for i in range(9):
        if board[i] == " ":
            board[i] = "O"
            if check_winner(board, "O"):
                return i
            board[i] = " "

# 2. Block player
    for i in range(9):
        if board[i] == " ":
            board[i] = "X"
            if check_winner(board, "X"):
                board[i] = " "
                return i
            board[i] = " "

# 3. Random move
    empty = [i for i in range(9) if board[i] == " "]
    return random.choice(empty)

# Game Modes
def play_game():
    while True:
        board = create_board()

        print("Choose Mode:")
        print("1. Human vs Human")
        print("2. Human vs Computer")
        mode = input("Enter choice (1/2): ")

        current_player = "X"

        while True:
            print_board(board)

            if mode == "2" and current_player == "O":
                print("Computer is thinking...")
                move = computer_move(board)
            else:
                try:
                    move = int(input("Player {current_player}, enter position (1-9): ")) - 1
                    if move < 0 or move > 8 or board[move] != " ":
                        print("Invalid move! Try again.")
                        continue
                except:
                    print("Enter a valid number!")
                    continue

            board[move] = current_player

            if check_winner(board, current_player):
                print_board(board)
                if mode == "2" and current_player == "O":
                    print(" Computer wins!")
                else:
                    print(" Player {current_player} wins!")
                break

            if is_draw(board):
                print_board(board)
                print("It's a draw!")
                break

            current_player = "O" if current_player == "X" else "X"
#  Restart Option 
        restart = input("Do you want to play again? (yes/no): ").lower()
        if restart != "yes":
            print("Thanks for playing! ")
            break

#  Start 
play_game()