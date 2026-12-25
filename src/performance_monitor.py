import time
from functools import wraps


def monitor_performance(function):

    @wraps(function)
    def wrapper(*args, **kwargs):

        start_time = time.perf_counter()

        print(f"\nStarting: {function.__name__}")

        try:
            result = function(*args, **kwargs)
            return result

        finally:
            end_time = time.perf_counter()

            execution_time = end_time - start_time

            print(f"Completed: {function.__name__}")
            print(
                f"Execution time: {execution_time:.4f} seconds"
            )

    return wrapper
