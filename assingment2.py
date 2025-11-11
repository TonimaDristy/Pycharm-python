graph = {
    'A': [('B', 2), ('C', 1)],
    'B': [('A', 2), ('D', 4), ('E', 6)],
    'C': [('A', 1), ('F', 5), ('G', 2)],
    'D': [('B', 4), ('H', 3)],
    'E': [('B', 6), ('I', 2)],
    'F': [('C', 5)],
    'G': [('C', 2), ('J', 7)],
    'H': [('D', 3)],
    'I': [('E', 2), ('J', 4), ('K', 1)],
    'J': [('G', 7), ('I', 4)],
    'K': [('I', 1)]
}

def dfs(graph, start, goal):
    stack = [(start, [start], 0)]
    visited = set()

    while stack:
        node, path, cost = stack.pop()
        if node == goal:
            return path, cost
        if node not in visited:
            visited.add(node)
            for neighbor, weight in reversed(graph[node]):
                if neighbor not in visited and neighbor not in path:
                    stack.append((neighbor, path + [neighbor], cost + weight))
    return None, 0

path, total_cost = dfs(graph, 'A', 'K')
print("Path:", path)
print("Total Cost:", total_cost)

