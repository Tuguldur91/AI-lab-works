from collections import deque
import heapq

# Class definition for the undirected graph
class UndirectedGraph:
    def __init__(self, graph_dict):
        self.graph = graph_dict
    
    def neighbour(self, node):
        return self.graph.get(node, {})

# Graph definition
romania_map = UndirectedGraph(dict(
    Arad=dict(Zerind=75, Sibiu=140, Timisoara=118),
    Zerind=dict(Arad=75, Oradea=71),  
    Sibiu=dict(Arad=140, Fagaras=99, Rimnicu=80, Oradea=151),
    Timisoara=dict(Arad=118, Lugoj=111),
    Bucharest=dict(Urziceni=85, Pitesti=101, Giurgiu=90, Fagaras=211),
    Craiova=dict(Drobeta=120, Rimnicu=146, Pitesti=138),
    Drobeta=dict(Craiova=120, Mehadia=75),
    Eforie=dict(Hirsova=86),
    Fagaras=dict(Sibiu=99, Bucharest=211),
    Hirsova=dict(Eforie=86, Urziceni=98),
    Iasi=dict(Vaslui=92, Neamt=87),
    Lugoj=dict(Timisoara=111, Mehadia=70),
    Oradea=dict(Zerind=71, Sibiu=151),
    Pitesti=dict(Rimnicu=97, Bucharest=101),
    Rimnicu=dict(Craiova=146, Pitesti=97, Sibiu=80),
    Urziceni=dict(Bucharest=85, Hirsova=98, Vaslui=142),
    Vaslui=dict(Iasi=92, Urziceni=142),
    Neamt=dict(Iasi=87),
    Mehadia=dict(Drobeta=75, Lugoj=70),
    Giurgiu=dict(Bucharest=90)
))

# DFS Algorithm (Depth-First Search) with cost calculation
def dfs(graph, start, goal):
    stack = [(start, [start], 0)]  # node, path, cost
    visited = set()
    while stack:
        (node, path, cost) = stack.pop()
        if node not in visited:
            visited.add(node)
            if node == goal:
                return path, cost
            for neighbour, edge_cost in graph.neighbour(node).items():
                stack.append((neighbour, path + [neighbour], cost + edge_cost))
    return None, None  # If no path is found

# BFS Algorithm (Breadth-First Search) with cost calculation
def bfs(graph, start, goal):
    queue = deque([(start, [start], 0)])  # node, path, cost
    visited = set()
    while queue:
        (node, path, cost) = queue.popleft()
        if node not in visited:
            visited.add(node)
            if node == goal:
                return path, cost
            for neighbour, edge_cost in graph.neighbour(node).items():
                queue.append((neighbour, path + [neighbour], cost + edge_cost))
    return None, None  # If no path is found

# UCS Algorithm (Uniform Cost Search) to find the path with the minimum cost
def ucs(graph, start, goal):
    # Priority queue to store the paths and their costs
    priority_queue = [(0, start, [start])]
    visited = set()
    while priority_queue:
        cost, node, path = heapq.heappop(priority_queue)
        if node not in visited:
            visited.add(node)
            if node == goal:
                return path, cost
            for neighbour, edge_cost in graph.neighbour(node).items():
                if neighbour not in visited:
                    heapq.heappush(priority_queue, (cost + edge_cost, neighbour, path + [neighbour]))
    return None, None  # If no path is found

# Run DFS, BFS, and UCS on the Romania map from Arad to Bucharest
start_node = "Arad"
goal_node = "Bucharest"

dfs_path, dfs_cost = dfs(romania_map, start_node, goal_node)
bfs_path, bfs_cost = bfs(romania_map, start_node, goal_node)
ucs_path, ucs_cost = ucs(romania_map, start_node, goal_node)

# Print results
print("DFS Path:", dfs_path)
print("DFS Cost:", dfs_cost)
print("BFS Path:", bfs_path)
print("BFS Cost:", bfs_cost)
print("UCS Path:", ucs_path)
print("UCS Cost:", ucs_cost)
