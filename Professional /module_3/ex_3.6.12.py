from math import factorial                   # функция из модуля math
import time

def factorial_recurrent(n):                  # рекурсивная функция
    if n == 0:
        return 1
    return n * factorial_recurrent(n - 1)


def factorial_classic(n):                    # итеративная функция
    f = 1
    for i in range(2, n + 1):
        f *= i
    return f


functions = [factorial_recurrent, factorial_classic, factorial]

def fast_factorial(n):
    results = {}
    for (i, f) in enumerate(functions):
        start = time.monotonic()
        f(n)
        end = time.monotonic()
        results[end - start] = f
    new = sorted(results)
    return results[new[0]].__name__

print(fast_factorial(900))
