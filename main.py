import dependencies
import argparse
import sys
from benchmarks import CPUBenchmarkController
from benchmarks.benchmark_utils import benchmark_display

parser = argparse.ArgumentParser(description="An CLI to benchmark your CPU and GPU", formatter_class=argparse.RawDescriptionHelpFormatter)
parser.add_argument('-dd', '--download-dependencies', action="store_true",
                    help="Downloads dependencies from 'dependencies.txt' if they are not installed")
parser.add_argument('-cd', '--check-dependencies', action="store_true",
                    help="Checks if you have the required dependncies listed in 'dependencies.txt'")

def main(args: argparse.Namespace):
    if args.check_dependencies:
        missing = dependencies.check_dependencies()
        if missing:
            print("Missing these dependencies:")
            for pkg in missing:
                print(pkg)
        else:
            print("All dependencies installed")
        sys.exit()
    if args.download_dependencies:
        status:str = dependencies.get_dependencies()
        print(status)
        sys.exit()
    if dependencies.check_dependencies():
        print(
            "There seem to be missing dependencies.\n"
            "Choose one of these commands to get them:\n"
            "`pip install -r requirements.txt`: Installs all dependencies.\n"
            "`python main.py -dd`: This also installs all dependencies.\n"
            "`python main.py -cd`: This lists all dependncies currently not installed."
        )

    import questionary

    print("=" * 40)
    print("CPU+GPU BENCHMARK TOOL".center(40))
    print("=" * 40)

    benchmark_device = questionary.select(
        "Which benchmark would you like to run?",
        choices=["Run CPU Benchmark", "Run GPU Benchmark"]
    ).ask()

    if benchmark_device is None:
        return
    if benchmark_device == "Run CPU Benchmark":
        cpu = CPUBenchmarkController()
        benchmark_type = questionary.select(
            "What type of benchmark would you like to run?",
            choices=["Single Core", "Multi Core", "All Cores", "Scaling"]
        ).ask()

        if benchmark_type is None:
            return
        if benchmark_type == "Single Core":
            cpu.set_active_cores(1)

            results = cpu.run_collatz(1000000, 1000000, 3)
            benchmark_display.display_benchmark_results(results, 1)
        if benchmark_type == "Multi Core":
            valid_cores = [str(i) for i in range(1, cpu.available_cores + 1)]
            cores = questionary.select("How many cores would you like to use?", choices=valid_cores).ask()
            cpu.set_active_cores(int(cores))

            results = cpu.run_collatz(1000000, 1000000, 3)
            benchmark_display.display_benchmark_results(results, cores)
        if benchmark_type == "All Cores":
            cpu.set_active_cores(cpu.available_cores)

            results = cpu.run_collatz(1000000, 1000000, 3)
            benchmark_display.display_benchmark_results(results, cpu.available_cores)
        if benchmark_type == "Scaling":
            print("This will take a while...")
            results = cpu.benchmark_scaling()
            benchmark_display.display_scaling_results(results)
    if benchmark_device == "Run GPU Benchmark":
        print("COMING SOON!")


if __name__ == "__main__":
    args = parser.parse_args()
    main(args)