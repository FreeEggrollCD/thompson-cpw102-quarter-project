from multiprocessing import Pool, cpu_count
from functools import partial

def collatz(n:int) -> int:
    if n % 2 == 0:
        n //= 2
    else:
        n = (n * 3) + 1
    return n

def verify(loops:int, buffersize:int) -> bool:
    ones:int = 0
    for i in range(1,loops):
        buffer = 0
        while i != 1:
            if buffer > buffersize:
                return False
            i = collatz(i)
            buffer += 1
        ones += 1
    return True
    
def collatz_conj(cores:int, buffer:int, loops:int) -> int | Exception:
    verified_count:int = 0
    unverified_count:int = 0

    cores:int = cores
    buffer:int = buffer
    
    bound_verify = partial(verify, buffersize = buffer)

    pool = Pool(cores)
    try:
        for result in pool.imap_unordered(bound_verify, range(1, loops)):
            if result:
                verified_count += 1
            else:
                unverified_count += 1
        pool.close()
        pool.join()
        return 0
    except Exception as e:
        pool.terminate()
        pool.join()
        return e

        
if __name__ == "__main__":
    cores:int = cpu_count()
    buffer:int = 100000
    loops:int = 9999
    collatz_conj(cores, buffer, loops)