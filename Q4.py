"""Question 4. Find the minimum travel cost between two vertices."""

from math import inf


def minimum_cost(graph, start, finish):
    # Vertices are the indices of graph. Each neighbour entry is a list
    # [neighbour_index, edge_cost]. Costs must be non-negative
    # The brief assumes a connected graph and valid start and finish indices
    distance = [inf] * len(graph)
    settled = [False] * len(graph)
    distance[start] = 0

    for step in range(len(graph)):
        # Look for the cheapest unsettled vertex. None means we have not
        # picked a candidate yet in this scan
        current = None
        for vertex in range(len(graph)):
            if not settled[vertex]:
                if current is None or distance[vertex] < distance[current]:
                    current = vertex

        # Once this vertex is chosen, its distance is final. This also
        # handles start == finish, whose cost is zero.
        if current == finish:
            return distance[current]
        settled[current] = True

        # Try to reach each neighbour through the vertex we just chose
        for neighbour, edge_cost in graph[current]:
            new_cost = distance[current] + edge_cost
            if not settled[neighbour] and new_cost < distance[neighbour]:
                distance[neighbour] = new_cost


if __name__ == "__main__":
    # Each undirected edge appears in both endpoints' neighbour lists
    graph = [
        [[1, 4], [2, 1]],           # 0
        [[0, 4], [2, 2], [3, 1]],  # 1
        [[0, 1], [1, 2], [3, 6]],  # 2
        [[1, 1], [2, 6]],          # 3
    ]
    print("Minimum cost from 0 to 3:", minimum_cost(graph, 0, 3))
    print("Minimum cost from 2 to 2:", minimum_cost(graph, 2, 2))
