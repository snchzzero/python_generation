import time


def for_and_append(iterable):  # с использованием цикла for и метода append()
    result = []
    for elem in iterable:
        result.append(elem)
    return result


def list_comprehension(iterable):  # с использованием списочного выражения
    return [elem for elem in iterable]


def list_function(iterable):  # с использованием встроенной функции list()
    return list(iterable)

funcs = [for_and_append, list_comprehension, list_function]

def fast_func(funcs_, iterable):
    results = {}
    for (i, func) in enumerate(funcs_):
        start =time.monotonic()
        func(iterable)
        end = time.monotonic()
        results[end - start] = func.__name__
    new = sorted(results)
    return results[new[0]]


print(fast_func(funcs, range(100000)))