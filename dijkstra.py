import heapq


def dijkstra(graph, start):
    distances = {}
    for key in graph.keys():
        if key == start:
            distances[key] = 0
        else:
            distances[key] = float("inf")

    previous = {}
    for key in graph.keys():
        previous[key] = None

    priority_queue = []
    heapq.heappush(priority_queue, (0, start))

    # TODO: Implement the main Dijkstra loop, neighbor relaxation,
    # and shortest-path reconstruction.
