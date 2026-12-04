
import csv

from sorting import merge_sort
from knapsack import knapsack
from dijkstra import dijkstra
from tsp import nearest_neighbour
from performance import measure_time, save_runtime_chart

CAPACITY = 10


# Read parcel data from CSV file
def load_parcels():
    parcels = []

    with open("parcels.csv", "r") as file:
        reader = csv.DictReader(file)

        for row in reader:
            parcels.append({
                "id": int(row["id"]),
                "weight": int(row["weight"]),
                "priority": int(row["priority"]),
                "deadline": int(row["deadline"]),
                "location": row["location"]
            })

    return parcels


# Main function
def main():

    print("\n================================")
    print("       MINI COURIER PLANNER")
    print("================================")

    parcels = load_parcels()

    print("\nTOTAL PARCELS:", len(parcels))
    print("VEHICLE CAPACITY:", CAPACITY)

    # PHASE 2: MERGE SORT
    sorted_parcels, sort_time = measure_time(
        merge_sort, parcels
    )

    print("\n--- PARCEL SORTING ---")

    for p in sorted_parcels:
        print(
            "Parcel:", p["id"],
            "Deadline:", p["deadline"]
        )

    # PHASE 2: KNAPSACK DP
    (selected, max_priority), dp_time = measure_time(
        knapsack, sorted_parcels, CAPACITY
    )

    print("\n--- KNAPSACK PACKING PLAN ---")

    for p in selected:
        print(
            "Parcel:", p["id"],
            "Weight:", p["weight"],
            "Priority:", p["priority"]
        )

    total_weight = sum(
        p["weight"] for p in selected
    )

    print("Total Weight:", total_weight)
    print("Maximum Priority:", max_priority)

    # PHASE 3: GRAPH
    graph = {
        "Depot": [("A", 4), ("B", 7), ("D", 10), ("E", 8)],
        "A": [("Depot", 4), ("B", 2), ("C", 5)],
        "B": [("Depot", 7), ("A", 2), ("C", 3), ("D", 6)],
        "C": [("A", 5), ("B", 3), ("D", 2), ("E", 7)],
        "D": [("Depot", 10), ("B", 6), ("C", 2), ("E", 3)],
        "E": [("Depot", 8), ("C", 7), ("D", 3)]
    }

    # PHASE 3: DIJKSTRA
    print("\n--- DIJKSTRA SHORTEST PATH ---")

    locations = ["Depot"] + [
        p["location"] for p in selected
    ]

    distances = {}
    dijkstra_time = 0

    for location in locations:

        result, elapsed = measure_time(
            dijkstra, graph, location
        )

        distances[location] = result
        dijkstra_time += elapsed

    for location in locations:
        print(
            location,
            ":",
            distances["Depot"][location]
        )

    # PHASE 3: TSP
    route_data, tsp_time = measure_time(
        nearest_neighbour,
        locations,
        distances
    )

    route, total_distance = route_data

    print("\n--- DELIVERY ROUTE ---")
    print(" -> ".join(route))
    print("Total Route Distance:", total_distance)

    # PHASE 4: PERFORMANCE REPORT
    print("\n--- PERFORMANCE REPORT ---")

    print("Merge Sort Time:", sort_time)
    print("Knapsack DP Time:", dp_time)
    print("Dijkstra Time:", dijkstra_time)
    print("TSP Time:", tsp_time)

    # SAVE RUNTIME CHART
    save_runtime_chart({
        "Merge Sort": sort_time,
        "Knapsack": dp_time,
        "Dijkstra": dijkstra_time,
        "TSP": tsp_time
    })

    print("\n================================")
    print("       PROJECT COMPLETED")
    print("================================")


if __name__ == "__main__":
    main()
