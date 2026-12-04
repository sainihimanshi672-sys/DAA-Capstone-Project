
import time
import matplotlib.pyplot as plt


def measure_time(function, *args):
    start = time.perf_counter()
    result = function(*args)
    end = time.perf_counter()

    return result, end - start


def save_runtime_chart(runtimes):
    names = list(runtimes.keys())
    values = list(runtimes.values())

    plt.figure(figsize=(9, 5))
    plt.bar(names, values)

    plt.xlabel("Algorithms")
    plt.ylabel("Execution Time (seconds)")
    plt.title("Mini Courier Planner - Runtime Comparison")

    plt.tight_layout()
    plt.savefig("screenshots/runtime_chart.png")
    plt.close()

    print("Runtime chart saved successfully!")
