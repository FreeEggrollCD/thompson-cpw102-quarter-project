import unittest
from unittest.mock import patch

from benchmarks.cpu_benchmark_controller import CPUBenchmarkController


class TestCPUBenchmarkController(unittest.TestCase):
    # Initialization tests
    @patch("benchmarks.cpu_benchmark_controller.cpu_count", return_value=8)
    def test_default_core_count(self, mock_cpu_count):
        controller = CPUBenchmarkController()

        self.assertEqual(controller.available_cores, 8)
        self.assertEqual(controller.active_cores, 8)
        self.assertEqual(controller.results, {})

    @patch("benchmarks.cpu_benchmark_controller.cpu_count", return_value=8)
    def test_custom_core_count(self, mock_cpu_count):
        controller = CPUBenchmarkController(cores=4)

        self.assertEqual(controller.active_cores, 4)

    @patch("benchmarks.cpu_benchmark_controller.cpu_count", return_value=8)
    def test_rejects_non_integer_core_count(self, mock_cpu_count):
        with self.assertRaises(TypeError):
            CPUBenchmarkController(cores="4")

    @patch("benchmarks.cpu_benchmark_controller.cpu_count", return_value=8)
    def test_rejects_boolean_core_count(self, mock_cpu_count):
        with self.assertRaises(TypeError):
            CPUBenchmarkController(cores=True)

    @patch("benchmarks.cpu_benchmark_controller.cpu_count", return_value=8)
    def test_rejects_zero_cores(self, mock_cpu_count):
        with self.assertRaises(ValueError):
            CPUBenchmarkController(cores=0)

    @patch("benchmarks.cpu_benchmark_controller.cpu_count", return_value=8)
    def test_rejects_negative_cores(self, mock_cpu_count):
        with self.assertRaises(ValueError):
            CPUBenchmarkController(cores=-1)

    @patch("benchmarks.cpu_benchmark_controller.cpu_count", return_value=8)
    def test_rejects_more_than_available_cores(self, mock_cpu_count):
        with self.assertRaises(ValueError):
            CPUBenchmarkController(cores=9)

    # run_parallel tests
    @patch("benchmarks.cpu_benchmark_controller.cpu_count", return_value=8)
    @patch("benchmarks.cpu_benchmark_controller.Pool")
    @patch(
        "benchmarks.cpu_benchmark_controller.perf_counter",
        side_effect=[10.0, 12.5]
    )
    def test_run_parallel(
        self,
        mock_timer,
        mock_pool,
        mock_cpu_count
    ):
        controller = CPUBenchmarkController(cores=2)

        mock_results = [True, True, False]

        mock_pool.return_value.__enter__.return_value.map.return_value = (
            mock_results
        )

        results, execution_time = controller.run_parallel(
            function=lambda x: x,
            tasks=[1, 2, 3]
        )

        self.assertEqual(results, mock_results)
        self.assertEqual(execution_time, 2.5)

        mock_pool.assert_called_once_with(processes=2)

    # run_collatz tests
    @patch("benchmarks.cpu_benchmark_controller.cpu_count", return_value=8)
    def test_run_collatz_results(self, mock_cpu_count):
        controller = CPUBenchmarkController(cores=2)

        mock_execution_times = [2.0, 4.0, 3.0]
        mock_results = [True, True, False, True]

        with patch.object(
            controller,
            "run_parallel",
            side_effect=[
                (mock_results, time)
                for time in mock_execution_times
            ]
        ) as mock_parallel:

            results = controller.run_collatz(
                max_n=5,
                buffer=100,
                repetitions=3
            )

        self.assertEqual(mock_parallel.call_count, 3)

        self.assertEqual(results["numbers_tested"], 4)
        self.assertEqual(results["verified"], 3)
        self.assertEqual(results["not_verified"], 1)
        self.assertEqual(results["repetitions"], 3)

        self.assertEqual(results["execution_times"], mock_execution_times)
        self.assertEqual(results["average_time"], 3.0)
        self.assertEqual(results["median_time"], 3.0)
        self.assertEqual(results["minimum_time"], 2.0)
        self.assertEqual(results["maximum_time"], 4.0)

        self.assertEqual(results["numbers_per_second"], 1.3333)

        self.assertEqual(
            controller.results["collatz"],
            results
        )

    @patch("benchmarks.cpu_benchmark_controller.cpu_count", return_value=8)
    def test_run_collatz_rejects_invalid_repetitions(self, mock_cpu_count):
        controller = CPUBenchmarkController()

        with self.assertRaises(TypeError):
            controller.run_collatz(100, 100, repetitions="3")

        with self.assertRaises(TypeError):
            controller.run_collatz(100, 100, repetitions=True)

        with self.assertRaises(ValueError):
            controller.run_collatz(100, 100, repetitions=0)

        with self.assertRaises(ValueError):
            controller.run_collatz(100, 100, repetitions=-1)

    # set_active_cores tests
    @patch("benchmarks.cpu_benchmark_controller.cpu_count", return_value=8)
    def test_set_active_cores(self, mock_cpu_count):
        controller = CPUBenchmarkController()

        controller.set_active_cores(4)

        self.assertEqual(controller.active_cores, 4)

    @patch("benchmarks.cpu_benchmark_controller.cpu_count", return_value=8)
    def test_set_active_cores_rejects_invalid_values(self, mock_cpu_count):
        controller = CPUBenchmarkController()

        with self.assertRaises(TypeError):
            controller.set_active_cores("4")

        with self.assertRaises(TypeError):
            controller.set_active_cores(True)

        with self.assertRaises(ValueError):
            controller.set_active_cores(0)

        with self.assertRaises(ValueError):
            controller.set_active_cores(-1)

        with self.assertRaises(ValueError):
            controller.set_active_cores(9)

    # benchmark_scaling tests
    @patch("benchmarks.cpu_benchmark_controller.cpu_count", return_value=8)
    def test_benchmark_scaling(self, mock_cpu_count):
        controller = CPUBenchmarkController()

        with patch.object(
            controller,
            "run_collatz",
            side_effect=lambda *args: {
                "numbers_tested": 10,
                "active_cores": controller.active_cores
            }
        ) as mock_collatz:

            results = controller.benchmark_scaling()

        expected_core_counts = [1, 2, 4, 6, 8]

        self.assertEqual(list(results.keys()), expected_core_counts)
        self.assertEqual(mock_collatz.call_count, 5)

        for cores in expected_core_counts:
            self.assertEqual(results[cores]["active_cores"], cores)

        self.assertEqual(controller.active_cores, 8)

    @patch("benchmarks.cpu_benchmark_controller.cpu_count", return_value=5)
    def test_benchmark_scaling_odd_core_count(self, mock_cpu_count):
        controller = CPUBenchmarkController()

        with patch.object(
            controller,
            "run_collatz",
            return_value={"numbers_tested": 10}
        ):
            results = controller.benchmark_scaling()

        self.assertEqual(list(results.keys()), [1, 2, 4, 5])

    @patch("benchmarks.cpu_benchmark_controller.cpu_count", return_value=8)
    def test_benchmark_scaling_restores_cores_after_completion(
        self,
        mock_cpu_count
    ):
        controller = CPUBenchmarkController(cores=4)

        with patch.object(
            controller,
            "run_collatz",
            return_value={"numbers_tested": 10}
        ):
            controller.benchmark_scaling()

        self.assertEqual(controller.active_cores, 8)


if __name__ == "__main__":
    unittest.main()