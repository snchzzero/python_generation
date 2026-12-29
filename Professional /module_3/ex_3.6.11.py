import time

def get_the_fastest_func(funcs: list, arg):
    results = {}
    for func in funcs:
        start = time.monotonic()
        func(arg)
        end = time.monotonic()
        results[end - start] = func
    new = sorted(results)
    return results[new[0]]


def slow(arg):
    time.sleep(3)

def fast(arg):
    time.sleep(1)

funcs = [slow, fast]

print(get_the_fastest_func(funcs, 0))