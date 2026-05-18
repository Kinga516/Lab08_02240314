def create_graph_adj_list():
    """Create the undirected graph for Task 1 using an adjacency list."""
    return {
        'A': ['B', 'C'],
        'B': ['A', 'D', 'E'],
        'C': ['A', 'E'],
        'D': ['B'],
        'E': ['B', 'C'],
    }


def add_vertex(graph, vertex):
    """Add a vertex to the graph if it does not already exist."""
    if vertex not in graph:
        graph[vertex] = []


def add_edge(graph, u, v):
    """Add an undirected edge between vertices u and v."""
    if u not in graph:
        graph[u] = []
    if v not in graph:
        graph[v] = []
    if v not in graph[u]:
        graph[u].append(v)
    if u not in graph[v]:
        graph[v].append(u)


def display_graph(graph):
    """Display the adjacency list representation of the graph."""
    print('Graph Representation:')
    for vertex in sorted(graph):
        print(f"{vertex} -> {graph[vertex]}")


def bfs(graph, start):
    """Perform Breadth-First Search traversal from the start vertex."""
    visited = []
    queue = [start]

    while queue:
        vertex = queue.pop(0)
        if vertex not in visited:
            visited.append(vertex)
            for neighbor in graph.get(vertex, []):
                if neighbor not in visited and neighbor not in queue:
                    queue.append(neighbor)

    return visited


def dfs(graph, start, visited=None):
    """Perform Depth-First Search traversal from the start vertex."""
    if visited is None:
        visited = []

    visited.append(start)
    for neighbor in graph.get(start, []):
        if neighbor not in visited:
            dfs(graph, neighbor, visited)

    return visited


def main():
    # Task 1
    print('Task 1: Create a Graph Using Adjacency List')
    graph1 = create_graph_adj_list()
    display_graph(graph1)

    # Task 2
    print('\nTask 2: Add Vertices and Edges to the Graph')
    graph2 = {}
    for vertex in ['A', 'B', 'C', 'D']:
        add_vertex(graph2, vertex)
    add_edge(graph2, 'A', 'B')
    add_edge(graph2, 'A', 'C')
    add_edge(graph2, 'B', 'D')
    display_graph(graph2)

    # Task 3
    print('\nTask 3: Implement BFS Traversal')
    graph3 = {
        'A': ['B', 'C'],
        'B': ['A', 'D', 'E'],
        'C': ['A', 'F'],
        'D': ['B'],
        'E': ['B'],
        'F': ['C'],
    }
    bfs_result = bfs(graph3, 'A')
    print('BFS Traversal starting from A:')
    print(' '.join(bfs_result))

    # Task 4
    print('\nTask 4: Implement DFS Traversal')
    dfs_result = dfs(graph3, 'A')
    print('DFS Traversal starting from A:')
    print(' '.join(dfs_result))


if __name__ == '__main__':
    main()
 