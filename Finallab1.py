import heapq

def ucs(graph, start, goal):
    queue = [(0, start, [start])]
    visited = set()

    while queue:
        cost, node, path = heapq.heappop(queue)

        if node == goal:
            print("Total Path Cost:", cost)
            print("Path:", " -> ".join(path))
            return

        if node in visited:
            continue

        visited.add(node)

        for neighbor, weight in graph[node]:
            if neighbor not in visited:
                heapq.heappush(queue, (cost + weight, neighbor, path + [neighbor]))

graph = {
    'S': [('A', 2), ('B', 5)],
    'A': [('S', 2), ('C', 4), ('D', 7)],
    'B': [('S', 5), ('D', 3)],
    'C': [('A', 4), ('D', 1), ('G', 6)],
    'D': [('A', 7), ('B', 3), ('C', 1), ('G', 2)],
    'G': [('C', 6), ('D', 2)]
}
ucs(graph, 'S', 'G')
