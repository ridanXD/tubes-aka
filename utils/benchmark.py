
from time import perf_counter


def measure_time(algorithm, data, ascending=True):
    copied_data = data.copy()

    start = perf_counter()

    result = algorithm(copied_data, ascending)

    end = perf_counter()

    elapsed_time = (end - start) * 1000

    return result, elapsed_time
