import math
ROWS = 6
COLS = 7
PLAYER = 'X'
AI = 'O'
EMPTY = '.'
DEPTH = 4
def create_board():
    return [[EMPTY for _ in range(COLS)] for _ in range(ROWS)]
def print_board(board):
    for row in board:
        print(" ".join(row))
    print("0 1 2 3 4 5 6")
def drop_piece(board, col, piece):
    for row in range(ROWS - 1, -1, -1):
        if board[row][col] == EMPTY:
            board[row][col] = piece
            return True
    return False
def is_valid_location(board, col):
    return board[0][col] == EMPTY
def get_valid_moves(board):
    return [col for col in range(COLS) if is_valid_location(board, col)]
def winning_move(board, piece):
    for r in range(ROWS):
        for c in range(COLS - 3):
            if all(board[r][c + i] == piece for i in range(4)):
                return True
    for r in range(ROWS - 3):
        for c in range(COLS):
            if all(board[r + i][c] == piece for i in range(4)):
                return True
    for r in range(ROWS - 3):
        for c in range(COLS - 3):
            if all(board[r + i][c + i] == piece for i in range(4)):
                return True
    for r in range(3, ROWS):
        for c in range(COLS - 3):
            if all(board[r - i][c + i] == piece for i in range(4)):
                return True
    return False
def evaluate_window(window):
    score = 0
    if window.count(AI) == 4:
        score += 100
    elif window.count(AI) == 3 and window.count(EMPTY) == 1:
        score += 5
    elif window.count(AI) == 2 and window.count(EMPTY) == 2:
        score += 2
    if window.count(PLAYER) == 3 and window.count(EMPTY) == 1:
        score -= 8
    return score
def score_position(board):
    score = 0
    center = [board[r][COLS // 2] for r in range(ROWS)]
    score += center.count(AI) * 3
    for r in range(ROWS):
        for c in range(COLS - 3):
            window = board[r][c:c + 4]
            score += evaluate_window(window)
    for c in range(COLS):
        for r in range(ROWS - 3):
            window = [board[r + i][c] for i in range(4)]
            score += evaluate_window(window)
    for r in range(ROWS - 3):
        for c in range(COLS - 3):
            window = [board[r + i][c + i] for i in range(4)]
            score += evaluate_window(window)
    for r in range(3, ROWS):
        for c in range(COLS - 3):
            window = [board[r - i][c + i] for i in range(4)]
            score += evaluate_window(window)
    return score
def is_terminal(board):
    return (
        winning_move(board, PLAYER)
        or winning_move(board, AI)
        or len(get_valid_moves(board)) == 0
    )
def alpha_beta(board, depth, alpha, beta, maximizing):
    valid_moves = get_valid_moves(board)
    if depth == 0 or is_terminal(board):
        if winning_move(board, AI):
            return None, 100000
        elif winning_move(board, PLAYER):
            return None, -100000
        elif not valid_moves:
            return None, 0
        return None, score_position(board)
    if maximizing:
        value = -math.inf
        best_col = valid_moves[0]
        for col in valid_moves:
            temp_board = [row[:] for row in board]
            drop_piece(temp_board, col, AI)
            new_score = alpha_beta(temp_board, depth - 1, alpha, beta, False)[1]
            if new_score > value:
                value = new_score
                best_col = col
            alpha = max(alpha, value)
            if alpha >= beta:
                break
        return best_col, value
    else:
        value = math.inf
        best_col = valid_moves[0]
        for col in valid_moves:
            temp_board = [row[:] for row in board]
            drop_piece(temp_board, col, PLAYER)
            new_score = alpha_beta(temp_board, depth - 1, alpha, beta, True)[1]
            if new_score < value:
                value = new_score
                best_col = col
            beta = min(beta, value)
            if alpha >= beta:
                break
        return best_col, value
def play_game():
    board = create_board()
    game_over = False
    print("CONNECT FOUR")
    print("You are X | Computer is O\n")
    print_board(board)
    while not game_over:
        try:
            col = int(input("Enter column (0-6): "))
        except ValueError:
            print("Enter a valid number!")
            continue
        if col < 0 or col >= COLS or not is_valid_location(board, col):
            print("Invalid column! Try again.")
            continue
        drop_piece(board, col, PLAYER)
        print_board(board)
        if winning_move(board, PLAYER):
            print("Congratulations! You win!")
            break
        if not get_valid_moves(board):
            print("Game Draw!")
            break
        print("Computer is thinking...")
        col, score = alpha_beta(board, DEPTH, -math.inf, math.inf, True)
        drop_piece(board, col, AI)
        print("Computer chose column:", col)
        print_board(board)
        if winning_move(board, AI):
            print("Computer wins!")
            break
        if not get_valid_moves(board):
            print("Game Draw!")
            break
play_game()
