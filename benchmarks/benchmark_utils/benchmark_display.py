def display_scaling_results(results: dict):
    if not results:
        print("No benchmark results available.")
        return

    baseline_time = results[1]["average_time"]

    print("\n" + "=" * 100)
    print("CPU SCALING BENCHMARK RESULTS".center(100))
    print("=" * 100)

    print(
        f"{'Cores':<12}"
        f"{'Average (s)':<16}"
        f"{'Median (s)':<16}"
        f"{'Minimum (s)':<16}"
        f"{'Maximum (s)':<16}"
        f"{'Speedup':<12}"
        f"{'Efficiency':<12}"
    )

    print("-" * 90)

    for cores, data in results.items():
        average = data["average_time"]
        median = data["median_time"]
        minimum = data["minimum_time"]
        maximum = data["maximum_time"]

        speedup = baseline_time / average
        efficiency = (speedup / cores) * 100

        print(
            f"{cores:<12}"
            f"{average:<16.4f}"
            f"{median:<16.4f}"
            f"{minimum:<16.4f}"
            f"{maximum:<16.4f}"
            f"{speedup:<12.2f}"
            f"{efficiency:<12.2f}%"
        )

    print("=" * 90)