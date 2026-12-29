import time


def for_and_append():  # с использованием цикла for и метода append()
    iterations = 10_000_000
    result = []
    for i in range(iterations):
        result.append(i + 1)
    return result


def list_comprehension():  # с использованием списочного выражения
    iterations = 10_000_000
    return [i + 1 for i in range(iterations)]


funcs = [for_and_append, list_comprehension]

def fat_func(func_):
    results = {}
    for (i, func__) in enumerate(func_):
        start = time.monotonic()
        func__()
        end = time.monotonic()
        results[end - start] = func_[i]
    new = sorted(results)
    return results[new[0]].__name__



print(fat_func(funcs))