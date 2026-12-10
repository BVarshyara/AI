
def misplaced_tiles(state, goal):
    count = 0

    for i in range(9):
        if state[i] != 0 and state[i] != goal[i]:
            count += 1

    return count


def astar(start, goal):
    open_list = [(misplaced_tiles(start, goal), 0, start)]
    parent = {start: None}
    cost = {start: 0}
    visited = set()

    while open_list:
        open_list.sort(reverse=True)
        f, g, state = open_list.pop()

        if state == goal:
            path = []

            while state is not None:
                path.append(state)
                state = parent[state]

            return path[::-1]

        if state in visited:
            continue

        visited.add(state)

        zero = state.index(0)
        row = zero // 3
        col = zero % 3

        moves = [(-1, 0), (1, 0), (0, -1), (0, 1)]

        for dr, dc in moves:
            nr = row + dr
            nc = col + dc

            if 0 <= nr < 3 and 0 <= nc < 3:
                new_zero = nr * 3 + nc

                new_state = list(state)
                new_state[zero], new_state[new_zero] = (
                    new_state[new_zero], new_state[zero]
                )

                new_state = tuple(new_state)
                new_g = g + 1

                if new_g < cost.get(new_state, float('inf')):
                    cost[new_state] = new_g
                    parent[new_state] = state

                    h = misplaced_tiles(new_state, goal)
                    open_list.append((new_g + h, new_g, new_state))

    return None


def display(state):
    for i in range(0, 9, 3):
        print(state[i:i+3])
    print()


start = (2, 8, 3,
         1, 6, 4,
         7, 0, 5)

goal = (1, 2, 3,
        8, 0, 4,
        7, 6, 5)

solution = astar(start, goal)

if solution:
    print("Solution Found!")
    print("Number of moves:", len(solution) - 1)

    for step in solution:
        display(step)
else:
    print("No solution found!")
