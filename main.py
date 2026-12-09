import dependencies
import argparse
import sys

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
    

if __name__ == "__main__":
    args = parser.parse_args()
    main(args)