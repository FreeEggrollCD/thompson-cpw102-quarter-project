import importlib.metadata
import subprocess
import sys

def check_dependencies() -> set[str]:
    with open("requirements.txt") as depends:
        REQUIRED:set[str] ={line.strip() for line in depends}
    installed = {pkg.metadata["Name"].lower() for pkg in importlib.metadata.distributions()}
    missing = REQUIRED - installed

    return missing

def get_dependencies(install: bool) -> bool:
    missing = check_dependencies()

    if missing and install:
        subprocess.check_call([sys.executable, "-m", "pip", "install", *missing])
        return True
    else:
        return False

if __name__ == "__main__":
    print(check_dependencies())
    print(get_dependencies(True))