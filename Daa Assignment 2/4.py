import itertools

def tsp_bruteforce(graph):
    n = len(graph)
    cities = list(range(n))
    min_path = float('inf')
    best_route = None

    for perm in itertools.permutations(cities[1:]):
        route = [0] + list(perm) + [0]
        cost = sum(graph[route[i]][route[i+1]] for i in range(len(route)-1))
        if cost < min_path:
            min_path = cost
            best_route = route

    print(f"Best Route: {best_route}")
    print(f"Minimum Cost: {min_path}")

# Example graph (symmetric matrix)
graph = [
    [0, 2, 9, 10, 7],
    [1, 0, 6, 4, 3],
    [15, 7, 0, 8, 3],
    [6, 3, 12, 0, 9],
    [8, 5, 2, 4, 0]
]
tsp_bruteforce(graph)