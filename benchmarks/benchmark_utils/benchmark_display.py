SCREEN_WIDTH = 120

def display_scaling_results(results: dict):
    if not results:
        print("No benchmark results available.")
        return

    baseline_time = results[1]["average_time"]

    print("\n" + "=" * SCREEN_WIDTH)
    print("CPU SCALING BENCHMARK RESULTS".center(SCREEN_WIDTH))
    print("=" * SCREEN_WIDTH)

    print(
        f"{'Cores':<12}"
        f"{'Average (s)':<16}"
        f"{'Median (s)':<16}"
        f"{'Minimum (s)':<16}"
        f"{'Maximum (s)':<16}"
        f"{'Min MHz':<12}"
        f"{'Max MHz':<12}"
        f"{'Speedup':<12}"
        f"{'Efficiency':<12}"
    )

    print("-" * SCREEN_WIDTH)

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

    print("=" * SCREEN_WIDTH)

def display_benchmark_results(data: dict, cores: int):
    if not data:
        print("No benchmark results available.")
        return

    print("\n" + "=" * SCREEN_WIDTH)
    print("CPU BENCHMARK RESULTS".center(SCREEN_WIDTH))
    print("=" * SCREEN_WIDTH)

    print(f"{'Cores Used:':<20}{cores}")
    print(f"{'Numbers Tested:':<20}{data['numbers_tested']}")
    print(f"{'Verified:':<20}{data['verified']}")
    print(f"{'Not Verified:':<20}{data['not_verified']}")
    print(f"{'Repetitions:':<20}{data['repetitions']}")

    print("-" * SCREEN_WIDTH)

    print(
        f"{'Average (s)':<16}"
        f"{'Median (s)':<16}"
        f"{'Minimum (s)':<16}"
        f"{'Maximum (s)':<16}"
        f"{'Numbers/sec':<16}"
    )

    print("-" * SCREEN_WIDTH)

    print(
        f"{data['average_time']:<16.4f}"
        f"{data['median_time']:<16.4f}"
        f"{data['minimum_time']:<16.4f}"
        f"{data['maximum_time']:<16.4f}"
        f"{data['numbers_per_second']:<16.2f}"
    )

    print("=" * SCREEN_WIDTH)