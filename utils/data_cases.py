"""Persiapan kondisi data di luar pengukuran waktu algoritma."""

import random


CONDITIONS = ("Best Case", "Acak", "Worst Case", "Hampir Terurut")


def prepare_data(cars, n, condition, ascending=True, seed=42, swaps=None):
    """Siapkan n mobil; kasus hampir terurut memakai n//20 pertukaran tetangga.

    Jika swaps diberikan, nilainya menggantikan n//20. Pertukaran dipilih
    dengan PRNG lokal agar input dapat diulang tanpa mengubah random global.
    """
    if condition not in CONDITIONS:
        raise ValueError(f"Kondisi tidak dikenal: {condition}")
    if n < 0 or n > len(cars):
        raise ValueError("n harus berada antara 0 dan jumlah mobil")

    data = cars[:n].copy()
    if condition == "Acak":
        random.Random(seed).shuffle(data)
        return data

    data.sort(key=lambda car: car["selling_price"], reverse=not ascending)
    if condition == "Worst Case":
        data.reverse()
    elif condition == "Hampir Terurut" and n > 1:
        count = max(1, n // 20) if swaps is None else swaps
        if count < 0:
            raise ValueError("swaps tidak boleh negatif")
        rng = random.Random(seed)
        for _ in range(count):
            i = rng.randrange(n - 1)
            data[i], data[i + 1] = data[i + 1], data[i]
    return data
