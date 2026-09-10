"""A decorator that times how long a function takes to run."""

import time


def speed_calc_decorator(function):
    def wrapper_function(*args, **kwargs):
        start = time.time()
        result = function(*args, **kwargs)
        elapsed = time.time() - start
        print(f"The time elapsed in {function.__name__} was: {elapsed} seconds")
        return result
    return wrapper_function


@speed_calc_decorator
def fast_function():
    for i in range(1_000_000):
        i * i


@speed_calc_decorator
def slow_function():
    for i in range(10_000_000):
        i * i


if __name__ == "__main__":
    fast_function()
    slow_function()
