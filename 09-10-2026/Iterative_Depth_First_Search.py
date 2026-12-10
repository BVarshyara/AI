tree = {
    'A': ['B', 'C'],
    'B': ['D', 'E'],
    'C': ['F', 'G'],
    'D': [],
    'E': [],
    'F': [],
    'G': []
}
def dls(node, goal, depth):
    if node == goal:
        return True

    if depth == 0:
        return False

    for child in tree[node]:
        if dls(child, goal, depth - 1):
            return True

    return False


def iddfs(start, goal, max_depth):
    for depth in range(max_depth + 1):
        print("Depth:", depth)

        if dls(start, goal, depth):
            print("Goal found at depth", depth)
            return True

    print("Goal not found!")
    return False


iddfs('A', 'G', 3)
