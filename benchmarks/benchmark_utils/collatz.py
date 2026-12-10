def collatz(n:int) -> int:
    if n % 2 == 0:
        n //= 2
    else:
        n = (n * 3) + 1
    return n

def verify(n:int, buffersize:int) -> bool:
    if n < 0:
        raise ValueError("n must be a positive integer")

    steps = 0

    while n != 1 and steps < buffersize:
        n = collatz(n)
        steps += 1

    return n == 1

if __name__ == "__main__":
    print(verify(10, 1))