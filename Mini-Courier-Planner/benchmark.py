
import random
import time
import csv
import os
import matplotlib.pyplot as plt

from sorting import merge_sort
from knapsack import knapsack
from dijkstra import dijkstra
from tsp import nearest_neighbour


random.seed(42)


# Generate sample parcels
def generate_parcels(n):
    parcels = []

    for i in range(1, n + 1):
        parcels.append({
            "id": i,
            "weight": random.randint(1, 5),
            "priority": random.randint(1, 20),
            "deadline": random.randint(1, n),
            "location": "L" + str(i)
        })

    return parcels


# Generate connected graph
def generate_graph(n):
    nodes = ["Depot"] + [
        "L" + str(i) for i in range(1, n + 1)
    ]

    graph = {node: [] for node in nodes}

    def add_edge(u, v, weight):
        graph[u].append((v, weight))
        graph[v].append((u, weight))

    # Connect all nodes
    for i in range(len(nodes) - 1):
        add_edge(nodes[i], nodes[i + 1],
                 random.randint(1, 20))

    # Add extra roads
    for _ in range(2 * n):
        u, v = random.sample(nodes, 2)
        add_edge(u, v, random.randint(1, 20))

    return graph, nodes


# Performance testing
def run_benchmark():

    sizes = [5, 10, 50]

    results = {
        "Merge Sort": [],
        "Knapsack DP": [],
        "Dijkstra": [],
        "TSP": []
    }

    print("\n===== PERFORMANCE TESTING =====")

    for n in sizes:

        print("\nTesting", n, "parcels")

        parcels = generate_parcels(n)

        # Merge Sort
        start = time.perf_counter()
        sorted_parcels = merge_sort(parcels)
        sort_time = time.perf_counter() - start

        # Knapsack
        start = time.perf_counter()
        selected, value = knapsack(
            sorted_parcels, n * 3
        )
        dp_time = time.perf_counter() - start

        # Graph
        graph, nodes = generate_graph(n)

        # Dijkstra for all locations
        distances = {}

        start = time.perf_counter()

        for node in nodes:
            distances[node] = dijkstra(graph, node)

        dijkstra_time = time.perf_counter() - start

        # TSP
        start = time.perf_counter()

        route, distance = nearest_neighbour(
            nodes, distances
        )

        tsp_time = time.perf_counter() - start

        results["Merge Sort"].append(sort_time)
        results["Knapsack DP"].append(dp_time)
        results["Dijkstra"].append(dijkstra_time)
        results["TSP"].append(tsp_time)

        print("Parcels:", n)
        print("Selected:", len(selected))
        print("Maximum Priority:", value)
        print("Route Distance:", distance)
        print("Merge Sort:", sort_time)
        print("Knapsack:", dp_time)
        print("Dijkstra:", dijkstra_time)
        print("TSP:", tsp_time)

    # Save results in CSV
    with open("benchmark_results.csv", "w", newline="") as file:
        writer = csv.writer(file)

        writer.writerow([
            "Input Size",
            "Merge Sort",
            "Knapsack DP",
            "Dijkstra",
            "TSP"
        ])

        for i, n in enumerate(sizes):
            writer.writerow([
                n,
                results["Merge Sort"][i],
                results["Knapsack DP"][i],
                results["Dijkstra"][i],
                results["TSP"][i]
            ])

    # Create chart
    os.makedirs("screenshots", exist_ok=True)

    x = range(len(sizes))
    width = 0.2

    plt.figure(figsize=(10, 6))

    for i, (name, times) in enumerate(results.items()):
        positions = [
            j + (i - 1.5) * width for j in x
        ]

        plt.bar(
            positions,
            times,
            width=width,
            label=name
        )

    plt.xticks(list(x), sizes)
    plt.xlabel("Number of Parcels")
    plt.ylabel("Execution Time (Seconds)")
    plt.title("Algorithm Performance Comparison")
    plt.legend()
    plt.tight_layout()

    plt.savefig("screenshots/benchmark_chart.png")
    plt.close()

    print("\nBenchmark completed!")
    print("Results saved in benchmark_results.csv")
    print("Chart saved in screenshots/benchmark_chart.png")


if __name__ == "__main__":
    run_benchmark()
