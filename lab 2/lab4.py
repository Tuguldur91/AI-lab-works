import heapq

class UndirectedGraph:
    def __init__(self, graph_dict):
        self.graph = graph_dict
    
    def neighbour(self, node):
        return self.graph.get(node, {})

# Romania Map (Cities and their respective connections)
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

# Heuristic distances (straight-line, Euclidean distance) from each city to Bucharest
heuristic = {
    "Arad": 366,
    "Bucharest": 0,
    "Craiova": 160,
    "Dobreta": 242,
    "Eforie": 161,
    "Fagaras": 176,
    "Giurgiu": 77,
    "Hirsova": 151,
    "Iasi": 226,
    "Lugoj": 244,
    "Mehadia": 241,
    "Neamt": 234,
    "Oradea": 380,
    "Pitesti": 100,
    "Rimnicu": 193,
    "Sibiu": 253,
    "Timisoara": 329,
    "Urziceni": 80,
    "Vaslui": 199,
    "Zerind": 374
}

# A* Algorithm
def a_star(graph, start, goal):
    # Priority queue: (f(n), g(n), node, path)
    open_list = [(heuristic[start], 0, start, [start])]
    # To track visited nodes
    closed_list = set()
    while open_list:
        # Get the node with the lowest f(n)
        f, g, current_node, path = heapq.heappop(open_list)
        
        # If the node is the goal, return the path and cost
        if current_node == goal:
            return path, g
        
        # Mark current node as visited
        if current_node in closed_list:
            continue
        closed_list.add(current_node)
        
        # Expand neighbors
        for neighbor, edge_cost in graph.neighbour(current_node).items():
            if neighbor not in closed_list:
                new_g = g + edge_cost  # cost from start to neighbor
                new_f = new_g + heuristic[neighbor]  # f(n) = g(n) + h(n)
                heapq.heappush(open_list, (new_f, new_g, neighbor, path + [neighbor]))
    
    return None, None  # If no path is found

# Running A* algorithm from Arad to Bucharest
start_city = "Arad"
goal_city = "Bucharest"
path, cost = a_star(romania_map, start_city, goal_city)

# Output the results
print("A* Path:", path)
print("A* Cost:", cost)
