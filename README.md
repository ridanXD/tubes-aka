# AutoSort — Analisis Kompleksitas Algoritma

Pengurutan harga mobil bekas (`selling_price`) memakai Insertion Sort iteratif dan Merge Sort rekursif. Branch kerja anggota 2: `rizkya`.

## Setup

```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
```

`tkinter` juga perlu tersedia dari instalasi Python/sistem. Pada Arch Linux, jalankan `sudo pacman -S tk` bila muncul error `libtk8.6.so` (paket `tcl` terpasang sebagai dependensi). Pada distro lain, instal paket Tk yang sesuai. Dataset sudah ada di `dataset/cars.csv`; `.venv` dan `__pycache__` diabaikan Git.

## Menjalankan

```bash
python3 main.py                     # GUI
python3 -m unittest -v test_merge_sort.py
python3 benchmark_comparison.py    # 480 pengukuran, CSV + grafik
```

GUI menyediakan jumlah data, kondisi, arah, Insertion Sort, Merge Sort, reset, dan tombol Grafik Perbandingan. Jalankan benchmark terlebih dulu agar grafik tersedia. `utils/data_cases.py` menyiapkan kondisi sama untuk GUI/benchmark. Best Case terurut sesuai arah; Worst Case kebalikannya; Acak memakai `random.Random(seed).shuffle`; Hampir Terurut dimulai dari data terurut lalu `max(1, n//20)` pertukaran posisi berdekatan. GUI memakai seed 42. Benchmark memakai seed `42 + trial` untuk trial 0–9.

## Kontrak dan metodologi

`insertion_sort(data, ascending=True)` dan `merge_sort(data, ascending=True)` mengubah serta mengembalikan list mobil asal; keduanya stabil untuk harga sama. `SortingContext` memilih strategi, sedangkan `measure_time` menyalin list sebelum `perf_counter()` dan mengembalikan `(hasil, milidetik)`. Persiapan input, salinan benchmark, validasi dengan `sorted()`, dan gambar grafik berada di luar timer. Benchmark memakai input identik untuk dua algoritma pada setiap trial dan dijalankan ulang pada satu perangkat, bukan membandingkan hasil laptop anggota 1.

Ukuran: 100, 200, 400, 600, 800, 1000; kondisi: Best Case, Acak, Worst Case, Hampir Terurut; 10 trial per kombinasi; arah benchmark ascending. Total: 6 × 4 × 10 × 2 = 480 pengukuran. Kedua arah dan harga duplikat diuji terpisah di `test_merge_sort.py`. Keluaran: `benchmark_comparison.csv` (raw), `benchmark_comparison_summary.csv` (rata-rata), `grafik_perbandingan.png`, dan `benchmark_comparison_metadata.txt` (lingkungan/metode).

## Dokumen

- `docs/ADR-001-strategy-pattern.md`: Mini ADR.
- `docs/laporan_anggota_2.md` dan `.docx`: draft bagian C rekursif, D, dan E berdasarkan pengukuran aktual; grafik dan screenshot GUI tertanam di Word.
- `verification/`: catatan pengujian dan rollback perubahan awal.

Hasil awal anggota 1 di `benchmark_insertion.csv` dipertahankan sebagai dokumentasi, **bukan** pembanding final. Format laporan akhir, screenshot GUI, dan penggabungan dengan Word anggota 1 perlu dicek terhadap ketentuan resmi dosen.
