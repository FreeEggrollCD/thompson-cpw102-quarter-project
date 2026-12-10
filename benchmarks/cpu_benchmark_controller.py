from multiprocessing import Pool, cpu_count
from functools import partial
from time import perf_counter
import statistics
from typing import Any

from benchmarks.benchmark_utils.collatz import verify

class CPUBenchmarkController:
    def __init__(self, cores: int | None = None):
        self.available_cores = cpu_count()
        if cores is None:
            cores = self.available_cores
        if not isinstance(cores, int) or isinstance(cores, bool):
            raise TypeError("cores must be an integer")
        if cores < 1:
            raise ValueError("cores must be a positive integer")
        if cores > self.available_cores:
            raise ValueError(f"Requested {cores} cores, but only {self.available_cores} are available")

        self.active_cores = cores
        self.results = {}

    def run_parallel(self, function, tasks) -> tuple[list, float]:
        start = perf_counter()

        with Pool(processes=self.active_cores) as pool:
            results = pool.map(function, tasks)
        execution_time = perf_counter() - start

        return results, execution_time

    def run_collatz(self, max_n: int, buffer: int, repetitions: int = 3) ->  dict[str, int | list[Any] | Any]:
        if not isinstance(repetitions, int) or isinstance(repetitions, bool):
            raise TypeError("repetitions must be an integer")
        if repetitions < 1:
            raise ValueError("repetitions must be a positive integer")

        bound_verify = partial(verify, buffersize=buffer)
        numbers = range(2, max_n + 1)

        execution_times = []
        results = []

        for _ in range(repetitions):
            run_results, execution_time = self.run_parallel(bound_verify, numbers)

            results = run_results
            execution_times.append(round(execution_time, 4))

        average_time = round(statistics.mean(execution_times), 4)
        median_time = round(statistics.median(execution_times), 4)
        minimum_time = round(min(execution_times), 4)
        maximum_time = round(max(execution_times), 4)
        verified = sum(results)
        not_verified = len(results)- verified

        benchmark_results = {
            "numbers_tested": len(results),
            "verified": verified,
            "not_verified": not_verified,
            "repetitions": repetitions,
            "execution_times": execution_times,
            "average_time": average_time,
            "median_time": median_time,
            "minimum_time": minimum_time,
            "maximum_time": maximum_time,
            "numbers_per_second": round(len(results) / average_time, 4)
        }

        self.results["collatz"] = benchmark_results

        return benchmark_results

    def benchmark_scaling(self):
        core_counts = [1]

        for cores in range(2, self.available_cores + 1, 2):
            core_counts.append(cores)
        if core_counts[-1] != self.available_cores:
            core_counts.append(self.available_cores)

        results = {}

        for cores in core_counts:
            self.active_cores = cores

            run_result = self.run_collatz(1000000, 1000000, 3)
            results[cores] = run_result
        self.active_cores = self.available_cores

        return results

    def set_active_cores(self, cores: int):
        if not isinstance(cores, int) or isinstance(cores, bool):
            raise TypeError("cores must be an integer")
        if cores < 1:
            raise ValueError("cores must be a positive integer")
        if cores > self.available_cores:
            raise ValueError(f"Requested {cores} cores, but only {self.available_cores} are available")
        self.active_cores = cores