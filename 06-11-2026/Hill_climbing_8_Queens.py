import random
N = 8
def calculate_conflicts(board):
    conflicts = 0
    for i in range(N):
        for j in range(i + 1, N):
            if board[i] == board[j] or abs(board[i] - board[j]) == abs(i - j):
                conflicts += 1
    return conflicts
def print_board(board):
    for row in range(N):
        for col in range(N):
            if board[col] == row:
                print("Q", end=" ")
            else:
                print(".", end=" ")
        print()
def hill_climbing():
    board = [random.randint(0, 7) for _ in range(N)]
    iteration = 1

    while True:
        current_conflicts = calculate_conflicts(board)
        print("\nIteration:", iteration)
        print("Current Board:", board)
        print("Number of Conflicts:", current_conflicts)
        if current_conflicts == 0:
            print("Solution Found!")
            return board
        best_board = board[:]
        best_conflicts = current_conflicts
        for col in range(N):
            for row in range(N):
                if board[col] != row:
                    new_board = board[:]
                    new_board[col] = row
                    conflicts = calculate_conflicts(new_board)
                    if conflicts < best_conflicts:
                        best_conflicts = conflicts
                        best_board = new_board
        if best_conflicts >= current_conflicts:
            print("Conflict encountered! Restarting...")
            return None
        board = best_board
        iteration += 1
while True:
    solution = hill_climbing()
    if solution is not None:
        break
print("\n========== FINAL SOLUTION ==========")
print("Final Board:", solution)
print("\nFinal Chessboard:")
print_board(solution)
print("\nFinal Conflicts:", calculate_conflicts(solution))
