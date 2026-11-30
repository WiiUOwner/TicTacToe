import random
# Task 1
def create_board()->list:
    board=[[" "]*3 for _ in range(1,4)] # initializes board
    return board
# Task 2
def print_board(board): # prints board in command line with pretty decorations
    upper_row = "  "+"   ".join(str(i + 1) for i in range(len(board[0])))
    print(upper_row)
    for i in range(len(board)):
        left_column = " | ".join(board[i])
        print(i +1, left_column)
        if i < len(board) -1:
            print(" ---+---+---")
# Task 3
def player_move(board)->list: # player chooses where X goes
    clean_input = []
    while True: # checks user input
        try:
            chosen_space=input('Input coordinates (row, column) in the format "1,2" or "1 2"')
            break # end execution if it passes
        except ValueError: # if they put a letter or something
            print("Invalid Input!")
            continue # restart loop
    clean_input=chosen_space.replace(",", " ").split()
    for i in range(0, len(clean_input)):
        clean_input[i]=int(clean_input[i])
        clean_input[i]-=1 # converts 1 index into 0 index
    try:
        if board[clean_input[0]][clean_input[1]] != " ":
            print("Space Occupied!")
        else:
            board[clean_input[0]][clean_input[1]]="X"
    except IndexError:
        print("You did not print the correct number of numbers!")
    return board
# Task 4
def computer_move(board): # uses random library to choose computer move, can get unlucky
    while True:
        rand_x = random.randint(0,2)
        rand_y = random.randint(0,2)
        if board[rand_x][rand_y] != " ":
            continue
        else:
            board[rand_x][rand_y]="O"
            return board
# Task 5
def check_winner(board)->str: # checks every single possible win condition with an if/else (slopcode/coderot)
    # checks 3 horizontal lines if it's a win for X
    if board[0][0] == "X" and board[0][1] == "X" and board[0][2] == "X":
        return "X"
    elif board[1][0] == "X" and board[1][1] == "X" and board[1][2] == "X":
        return "X"
    elif board[0][0] == "X" and board[0][1] == "X" and board[0][2] == "X":
        return "X"
    # checks 3 vertical lines if it's a win for X
    if board[0][0] == "X" and board[1][0] == "X" and board[2][0] == "X":
        return "X"
    elif board[0][1] == "X" and board[1][1] == "X" and board[2][1] == "X":
        return "X"
    elif board[0][2] == "X" and board[1][2] == "X" and board[2][2] == "X":
        return "X"
    # checks 2 diagonals if it's a win for X
    if board[0][0] == "X" and board[1][1] == "X" and board[2][2] == "X":
        return "X"
    elif board[0][2] == "X" and board[1][1] == "X" and board[2][0] == "X":
        return "X"
    # checks if you die to a random ai
    if board[0][0] == "O" and board[0][1] == "O" and board[0][2] == "O":
        return "O"
    elif board[1][0] == "O" and board[1][1] == "O" and board[1][2] == "O":
        return "O"
    elif board[0][0] == "O" and board[0][1] == "O" and board[0][2] == "O":
        return "O"
    # checks 3 vertical lines if it's a win for Y
    if board[0][0] == "O" and board[1][0] == "O" and board[2][0] == "O":
        return "O"
    elif board[0][1] == "O" and board[1][1] == "O" and board[2][1] == "O":
        return "O"
    elif board[0][2] == "O" and board[1][2] == "O" and board[2][2] == "O":
        return "O"
    # checks 2 diagonals if it's a win for X
    if board[0][0] == "O" and board[1][1] == "O" and board[2][2] == "O":
        return "O"
    elif board[0][2] == "O" and board[1][1] == "O" and board[2][0] == "O":
        return "O"
    return "NONE"
# Task 6
def board_full(board): # checks if the board is filled
    # checks for draw
    for i in range(len(board)):
        for j in range(len(board)):
            if board[i][j] == " ":
                return "NONE"
    return "DRAW"

def main(): # function for work
    board = create_board()
    print_board(board)
    while True:
        board = player_move(board)
        board = computer_move(board)
        print_board(board)
        if board_full(board) == "DRAW":
            print("Game has ended in a draw!")
            break
        if check_winner(board) == "X":
            print("Game has ended in your victory!")
            break
        elif check_winner(board) == "O":
            print("Game has ended in your loss!")
            break
    while True:
        input("Input anything to exit.")
        break
if __name__ == "__main__":
    main()

