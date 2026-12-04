
def nearest_neighbour(locations, distances, start="Depot"):
    unvisited = set(locations)
    unvisited.discard(start)

    route = [start]
    current = start
    total_distance = 0

    while unvisited:
        next_location = min(
            unvisited,
            key=lambda node: distances[current][node]
        )

        total_distance += distances[current][next_location]

        route.append(next_location)
        unvisited.remove(next_location)
        current = next_location

    if current != start:
        total_distance += distances[current][start]
        route.append(start)

    return route, total_distance
