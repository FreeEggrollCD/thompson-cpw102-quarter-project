# [Project name]

## Project description

This project is a CPU and GPU(coming soon) benchmarking CLI software written in python.

## Author

Jonathon Thompson

## Environment setup

Python >= 3.14
Doowload libraries in `dependencies.txt` or optionally run the program with the `-d` flag

## Dependencies
TP = Third party  
PS = Python standard

The main project will use these libraries:  
(TP)questionary - for user input  
(PS)multiprocessing - for use in bencharking the cpu  
(PS)importlib*  
(PS)subprocess*  
(PS)sys*  
(PS)time - for timing the benchmarking process  
(PS)functools - for using the `partial` function to make functions usable in `multiprocessing`  
(PS)statistics - for calculating benchmarking results  
(PS)sys - for exiting the program if specific flags are parsed upon running  

*used in `dependencies.py` for automatic dependency installation

## Running the project

The program can be run using this command: `python3 main.py`.  
If dependency errors are present run with the `-dd` flag: `python3 main.py -dd`.  
To check if dependencies are installed, run with the `-cd` flag: `python3 main.py -cd`.

## Running the tests

The command for testing is : `python3 main.py -T`