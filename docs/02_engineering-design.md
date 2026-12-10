# Engineering Design Document


## Overview

This CLI program will be used to benchmark the CPU. The GPU benchmarking was far more difficult than I had expected, 
and as such I will not be covering it in this document. Drive benchmarking was also dropped due to unreliable pure python 
methods that wouldn't skew the data. I've also had to scrap the verbosity feature due to not finding an elegant method 
to implement it that would involve many, many flags

## System Diagrams

![Project Flow Diagram](Diagram.png)
![System Diagram](Structure.png)

## Technical Details


### Inputs

Upon running the program, the user will be prompted to choose which benchmarking options they would like to run.
The choices are CPU and GPU. However, GPU benchmarking is not yet implemented.

#### Handling bad inputs

Bad inputs cannot be given to the program as the user is given a set of options to choose from. If the program runs into an error
the crash will result in a message to the user letting them know what went wrong so that a bug report can be made.

### Logic

Using questionary, the user is given choices and prompted to choose. Depending on the choice, the program will move onto the next step.
Upon choosing CPU for benchmarking, the program will ask what type of benchmarking it should run.
The 4 benchmarking options are Single Core, Multi Core, All cores, and Scaling.
Scaling benchmarking starts its benhcmark using 1 cpu core and then increases the number of cores until the maximum number of cores is reached.
Once Scaling is complete, the program outputs the results in a table.

### Functions

All benchmarking functions for the CPU are located in the CPUBenchmarkController class.
The first function, `run_parallel()` takes a function as the first parameter and a range of numbers as the second parameter.
This allows the function to be run on multiple cores, splitting the work up amongst the cores.
The second function, `run_collatz()` uses the collatz conjecture as the benchmarking function. The collatz function is passed 
to `run_parallel()` to be run on multiple cores. The numbers used to run the collatz conjecture are hardcoded for the sake of repeatability 
and consistent results.
The third function, `benchmark_scaling()` is a wrapper function that runs `run_collatz()` on an increasing number of cores.
The last function, `set_active_cores()` is used to set the number of cores that will be used for benchmarking.

### Libraries

A comprehensive list of libraries and their uses can be found in the `README.md`.  
Though a library I made extensive use of was multiprocessing as it allowed me to use every available CPU core.  
This allowed for more thorough benchmarking of the CPU.
Questionary was used for simplifying the choice of benchmarking options and to prevent from tedious typing.

### Output

A summary of the benchmark will be printed to the screen.
The output is formatted like the following:
Non Scaling Benchmark Results:
```
========================================================================================================================
                                                 CPU BENCHMARK RESULTS                                                  
========================================================================================================================
Cores Used:         1
Numbers Tested:     999999
Verified:           999999
Not Verified:       0
Repetitions:        3
------------------------------------------------------------------------------------------------------------------------
Average (s)     Median (s)      Minimum (s)     Maximum (s)     Numbers/sec     
------------------------------------------------------------------------------------------------------------------------
7.8225          7.8171          7.7801          7.8703          127836.24       
========================================================================================================================
```
Scaled Benchmark Results:
```
========================================================================================================================
                                             CPU SCALING BENCHMARK RESULTS                                              
========================================================================================================================
Cores       Average (s)     Median (s)      Minimum (s)     Maximum (s)     Min MHz     Max MHz     Speedup     Efficiency  
------------------------------------------------------------------------------------------------------------------------
1           7.8120          7.7887          7.7715          7.8757          1.00        100.00      %
2           3.9896          3.9932          3.9723          4.0034          1.96        97.90       %
4           2.1526          2.1773          2.0964          2.1840          3.63        90.73       %
6           1.4450          1.4209          1.4153          1.4987          5.41        90.10       %
8           1.0948          1.0827          1.0735          1.1283          7.14        89.19       %
10          0.9027          0.9032          0.8841          0.9208          8.65        86.54       %
12          0.7588          0.7587          0.7557          0.7621          10.30       85.79       %
14          0.7907          0.7969          0.7695          0.8057          9.88        70.57       %
16          0.7279          0.7360          0.7116          0.7362          10.73       67.08       %
18          0.7035          0.7061          0.6973          0.7072          11.10       61.69       %
20          0.6824          0.6867          0.6664          0.6942          11.45       57.24       %
22          0.6859          0.6737          0.6684          0.7155          11.39       51.77       %
24          0.6369          0.6379          0.6266          0.6462          12.27       51.11       %
========================================================================================================================

```