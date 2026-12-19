"""Benchmark kedua algoritma pada input dan perangkat yang sama."""

import csv
from datetime import datetime, timezone
from pathlib import Path
import platform
from statistics import mean

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

from algorithms.insertion_sort import insertion_sort
from algorithms.merge_sort import merge_sort
from utils.benchmark import measure_time
from utils.data_cases import CONDITIONS, prepare_data
from utils.dataset import load_dataset


SIZES = (100, 200, 400, 600, 800, 1000)
REPETITIONS = 10
ALGORITHMS = (("Insertion Sort", insertion_sort), ("Merge Sort", merge_sort))
ROOT = Path(__file__).resolve().parent


def main():
    cars = load_dataset()
    rows = []
    for n in SIZES:
        for condition in CONDITIONS:
            for trial in range(REPETITIONS):
                seed = 42 + trial
                data = prepare_data(cars, n, condition, ascending=True, seed=seed)
                expected = sorted(data, key=lambda car: car["selling_price"])
                for name, algorithm in ALGORITHMS:
                    result, elapsed = measure_time(algorithm, data, ascending=True)
                    if result != expected:
                        raise AssertionError(f"Hasil salah: {name}, n={n}, {condition}, trial={trial}")
                    rows.append({"n": n, "condition": condition, "trial": trial,
                                 "seed": seed, "algorithm": name,
                                 "elapsed_ms": f"{elapsed:.6f}", "valid": True})

    raw_path = ROOT / "benchmark_comparison.csv"
    with raw_path.open("w", newline="", encoding="utf-8") as file:
        writer = csv.DictWriter(file, fieldnames=rows[0].keys())
        writer.writeheader()
        writer.writerows(rows)

    averages = []
    for condition in CONDITIONS:
        for name, _ in ALGORITHMS:
            for n in SIZES:
                samples = [float(row["elapsed_ms"]) for row in rows
                           if row["condition"] == condition and row["algorithm"] == name
                           and row["n"] == n]
                averages.append({"condition": condition, "algorithm": name,
                                 "n": n, "repetitions": len(samples),
                                 "mean_ms": f"{mean(samples):.6f}"})
    summary_path = ROOT / "benchmark_comparison_summary.csv"
    with summary_path.open("w", newline="", encoding="utf-8") as file:
        writer = csv.DictWriter(file, fieldnames=averages[0].keys())
        writer.writeheader()
        writer.writerows(averages)

    fig, axes = plt.subplots(2, 2, figsize=(11, 7), constrained_layout=True)
    for ax, condition in zip(axes.flat, CONDITIONS):
        for name, _ in ALGORITHMS:
            points = [row for row in averages
                      if row["condition"] == condition and row["algorithm"] == name]
            ax.plot([row["n"] for row in points],
                    [float(row["mean_ms"]) for row in points], marker="o", label=name)
        ax.set(title=condition, xlabel="Jumlah mobil (n)", ylabel="Rata-rata waktu (ms)")
        ax.grid(alpha=0.3)
        ax.legend()
    chart_path = ROOT / "grafik_perbandingan.png"
    fig.savefig(chart_path, dpi=160)
    plt.close(fig)

    metadata_path = ROOT / "benchmark_comparison_metadata.txt"
    metadata_path.write_text(
        f"UTC: {datetime.now(timezone.utc).isoformat()}\n"
        f"Perangkat: {platform.platform()}\nPython: {platform.python_version()}\n"
        "Arah: ascending\nUkuran: 100, 200, 400, 600, 800, 1000\n"
        "Pengulangan: 10 per ukuran dan kondisi\nSeed: 42 + trial (0..9)\n"
        "Hampir Terurut: max(1, n//20) pertukaran elemen berdekatan\n"
        "Input identik untuk kedua algoritma pada tiap trial.\n"
        "Salinan input oleh measure_time sebelum timer; validasi dan grafik di luar timer.\n",
        encoding="utf-8")
    print(f"PASS {len(rows)} eksekusi tervalidasi")
    for path in (raw_path, summary_path, chart_path, metadata_path):
        print(path)


if __name__ == "__main__":
    main()
