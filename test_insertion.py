
import csv
import random
from statistics import mean

from algorithms.insertion_sort import insertion_sort
from utils.dataset import load_dataset
from utils.benchmark import measure_time


SIZES = [100, 200, 400, 600, 800, 1000]
REPETITIONS = 10


def prepare_data(cars, n, condition, seed):
    data = cars[:n].copy()

    if condition == "Best Case":
        data.sort(
            key=lambda car: car["selling_price"]
        )

    elif condition == "Worst Case":
        data.sort(
            key=lambda car: car["selling_price"],
            reverse=True
        )

    else:
        random.Random(seed).shuffle(data)

    return data


def main():
    cars = load_dataset()
    records = []

    print("=== BENCHMARK INSERTION SORT ===")
    print("Pengulangan:", REPETITIONS)
    print()

    print(
        f"{'n':>6} | "
        f"{'Best (ms)':>12} | "
        f"{'Acak (ms)':>12} | "
        f"{'Worst (ms)':>12}"
    )

    print("-" * 51)

    for n in SIZES:
        averages = []

        for condition in [
            "Best Case",
            "Acak",
            "Worst Case"
        ]:
            times = []

            for trial in range(REPETITIONS):
                data = prepare_data(
                    cars, n, condition, 42 + trial
                )

                result, elapsed = measure_time(
                    insertion_sort,
                    data,
                    ascending=True
                )

                expected = sorted(
                    data,
                    key=lambda car: car["selling_price"]
                )

                assert result == expected, (
                    "Pengurutan gagal!"
                )

                times.append(elapsed)

            average = mean(times)
            averages.append(average)

            records.append({
                "n": n,
                "condition": condition,
                "repetitions": REPETITIONS,
                "average_ms": round(average, 6)
            })

        print(
            f"{n:>6} | "
            f"{averages[0]:>12.4f} | "
            f"{averages[1]:>12.4f} | "
            f"{averages[2]:>12.4f}"
        )

    with open(
        "benchmark_insertion.csv",
        "w",
        newline="",
        encoding="utf-8"
    ) as file:
        writer = csv.DictWriter(
            file,
            fieldnames=[
                "n",
                "condition",
                "repetitions",
                "average_ms"
            ]
        )

        writer.writeheader()
        writer.writerows(records)

    print("\nSemua pengujian berhasil!")
    print("Hasil disimpan: benchmark_insertion.csv")


if __name__ == "__main__":
    main()
