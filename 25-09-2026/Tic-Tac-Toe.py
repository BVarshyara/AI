def print_board(board):
    print()
    for i in range(3):
        print(" | ".join(board[i]))
        if i < 2:
            print("--+---+--")
    print()

def check_winner(board):
    for i in range(3):
        if board[i][0] == board[i][1] == board[i][2] != " ":
            return board[i][0]
        if board[0][i] == board[1][i] == board[2][i] != " ":
            return board[0][i]
    if board[0][0] == board[1][1] == board[2][2] != " ":
        return board[0][0]
    if board[0][2] == board[1][1] == board[2][0] != " ":
        return board[0][2]
    return None
def minimax(board, is_max):
    winner = check_winner(board)
    if winner == "O":
        return 1
    if winner == "X":
        return -1
    if all(cell != " " for row in board for cell in row):
        return 0
    if is_max:
        best = -100
        for i in range(3):
            for j in range(3):
                if board[i][j] == " ":
                    board[i][j] = "O"
                    score = minimax(board, False)
                    board[i][j] = " "
                    best = max(best, score)
        return best
    else:
        best = 100
        for i in range(3):
            for j in range(3):
                if board[i][j] == " ":
                    board[i][j] = "X"
                    score = minimax(board, True)
                    board[i][j] = " "
                    best = min(best, score)
        return best
def computer_move(board):
    best_score = -100
    move = None
    for i in range(3):
        for j in range(3):
            if board[i][j] == " ":
                board[i][j] = "O"
                score = minimax(board, False)
                board[i][j] = " "
                if score > best_score:
                    best_score = score
                    move = (i, j)
    if move:
        board[move[0]][move[1]] = "O"
def play_game():
    board = [[" " for _ in range(3)] for _ in range(3)]
    print("TIC-TAC-TOE")
    print("You are X")
    print("Computer is O")
    while True:
        print_board(board)
        row = int(input("Enter row (1-3): ")) - 1
        col = int(input("Enter column (1-3): ")) - 1
        if row < 0 or row > 2 or col < 0 or col > 2:
            print("Invalid position!")
            continue
        if board[row][col] != " ":
            print("Position already occupied!")
            continue
        board[row][col] = "X"
        if check_winner(board) == "X":
            print_board(board)
            print("You Win!")
            break
        if all(cell != " " for r in board for cell in r):
            print_board(board)
            print("It's a Draw!")
            break
        print("Computer's turn...")
        computer_move(board)
        if check_winner(board) == "O":
            print_board(board)
            print("Computer Wins!")
            break
        if all(cell != " " for r in board for cell in r):
            print_board(board)
            print("It's a Draw!")
            break
play_game()
