def has_path(graph, start, end, visited=None):
    if visited is None:
        visited = set()

    if start == end:
        return True

    visited.add(start)

    for neighbor in graph.get(start, []):
        if neighbor not in visited:
            if has_path(graph, neighbor, end, visited):
                return True

    return False

big_graph = {
    'A': ['B', 'C'],
    'B': ['D', 'F'],
    'C': ['E'],
    'D': ['G'],
    'E': [],
    'F': ['E'],
    'G': []
}

print(has_path(big_graph, 'A', 'G'))  # True
print(has_path(big_graph, 'C', 'G'))  # False
print(has_path(big_graph, 'B', 'E'))  # True
print(has_path(big_graph, 'G', 'A'))  # False
