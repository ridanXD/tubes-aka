# AutoSort — Pengurutan Harga Jual Mobil Bekas dengan Insertion Sort dan Merge Sort

**Tugas Besar Analisis Kompleksitas Algoritma · Studi kasus nomor 50 · Semester Ganjil 2026/2027**

Program Studi S1 Rekayasa Perangkat Lunak, Fakultas Informatika, Telkom University

Dosen pengampu: Moch Nurul Indra Fauzan

| Anggota | NIM |
|---|---|
| Kemas Faris Rahardiansyah | 103022400008 |
| Rizkya Ramdan | 103022430016 |

AutoSort adalah aplikasi desktop untuk mengurutkan harga jual mobil bekas (`selling_price`) dengan **Insertion Sort iteratif** dan **Merge Sort rekursif**. README ini mengadaptasi laporan PDF kelompok menjadi Markdown dan memperbarui bagian pengujian yang di PDF masih menyatakan Merge Sort belum selesai, menggunakan hasil benchmark kedua algoritma yang sudah tersedia di repositori.

## BAB I — Pendahuluan

### 1.1 Latar belakang

Showroom mobil bekas perlu menyajikan data kendaraan secara terstruktur agar harga jual dapat dibandingkan dari yang terendah ke tertinggi maupun sebaliknya. Semakin besar jumlah data, semakin penting pemilihan algoritma pengurutan yang efisien. Proyek ini memakai *Vehicle Dataset from CarDekho* dan membandingkan dua pendekatan: iteratif (Insertion Sort) dan rekursif (Merge Sort).

### 1.2 Rumusan masalah dan tujuan

Bagaimana kedua algoritma mengurutkan harga mobil, berapa kompleksitas waktu dan ruangnya, serta bagaimana ukuran dan kondisi awal data memengaruhi waktu eksekusi? Tujuan proyek adalah mengimplementasikan sendiri kedua algoritma, membandingkan analisis matematis dengan hasil pengukuran, dan menyediakan aplikasi yang menampilkan data terurut beserta durasinya.

### 1.3 Batasan dan manfaat

Dataset yang digunakan adalah *Car details v3.csv* dengan **8.128 record**, disimpan sebagai [`dataset/cars.csv`](dataset/cars.csv). Kunci pengurutan hanya `selling_price` dalam Indian Rupee (INR); `name`, `year`, `fuel`, dan `transmission` ditampilkan sebagai informasi tambahan. Aplikasi mendukung ascending dan descending. Benchmark perbandingan memakai ukuran 100, 200, 400, 600, 800, dan 1.000 serta kondisi Best Case, Acak, Worst Case, dan Hampir Terurut. Hasilnya membantu memahami kapan algoritma iteratif atau rekursif lebih sesuai berdasarkan karakteristik data.

## BAB II — Landasan teori

### 2.1 Analisis kompleksitas algoritma

Algoritma adalah rangkaian langkah sistematis yang mengubah masukan menjadi keluaran. Pada proyek ini, ukuran masukan **n** adalah jumlah record mobil dan operasi dasar adalah perbandingan harga. Kompleksitas waktu menggambarkan pertumbuhan jumlah operasi, sedangkan kompleksitas ruang tambahan menggambarkan memori selain masukan yang diperlukan algoritma. Notasi **O** menyatakan batas atas asimtotik, **Ω** batas bawah, dan **Θ** batas ketat.

*Best case* membutuhkan operasi minimum; *worst case* maksimum; *average case* adalah ekspektasi berdasarkan distribusi masukan tertentu. Skenario data acak dalam benchmark merupakan pengujian empiris, **bukan** pembuktian average case matematis. Waktu aktual juga dipengaruhi implementasi Python, perangkat, dan aktivitas sistem.

### 2.2 Insertion Sort (iteratif)

[`insertion_sort`](algorithms/insertion_sort.py) membangun bagian data terurut dari kiri ke kanan. Setiap elemen dijadikan `key`; elemen sebelumnya yang tidak sesuai digeser ke kanan, lalu `key` disisipkan. Perbandingan ketat (`>` untuk ascending dan `<` untuk descending) mempertahankan urutan relatif mobil dengan harga sama, sehingga implementasi ini stabil.

Untuk n ≥ 1, loop luar berjalan n−1 kali. Pada **best case**, data telah terurut: satu perbandingan harga per iterasi tanpa pergeseran, sehingga `C_best(n) = n−1` dan `T_best(n) = Θ(n)`. Pada **worst case teoretis**, semua harga berbeda dan data terurut terbalik: iterasi ke-i melakukan i perbandingan dan i pergeseran, sehingga `C_worst(n) = Σ(i=1..n−1) i = n(n−1)/2` dan `T_worst(n) = Θ(n²)`. Untuk **average case teoretis** berupa permutasi seragam dari harga berbeda, ekspektasi inversi adalah `n(n−1)/4`; perbandingan penghenti loop menambah O(n), jadi `T_avg(n) = Θ(n²)`. Ruang tambahan algoritma adalah `Θ(1)`.

Harga duplikat pada dataset membuat pembalikan data terurut dalam benchmark hanya **pendekatan worst case**, bukan jaminan jumlah perbandingan maksimum teoretis.

### 2.3 Merge Sort (rekursif)

[`merge_sort`](algorithms/merge_sort.py) membelah list menjadi dua hingga ukuran 0 atau 1, mengurutkan tiap bagian secara rekursif, lalu menggabungkannya. Ketika harga sama, elemen sisi kiri dipilih lebih dahulu (`<=` atau `>=`), sehingga implementasi juga stabil. Relasi waktu `T(n) = 2T(n/2) + Θ(n)` dan `T(1) = Θ(1)` menghasilkan `Θ(n log n)` pada best, average, dan worst case. Slicing dan list sementara membutuhkan ruang tambahan puncak `Θ(n)`; stack rekursi `Θ(log n)` tercakup dalam batas tersebut.

| Algoritma | Best case | Average case | Worst case | Ruang tambahan |
|---|---:|---:|---:|---:|
| Insertion Sort | Θ(n) | Θ(n²) | Θ(n²) | Θ(1) |
| Merge Sort | Θ(n log n) | Θ(n log n) | Θ(n log n) | Θ(n) |

### 2.4 Running time dan teknologi

[`measure_time`](utils/benchmark.py) memakai `time.perf_counter()` dan melaporkan durasi dalam milidetik. Salinan input dibuat **sebelum** timer; pembacaan CSV, persiapan kondisi, validasi, dan grafik juga di luar timer. Proyek menggunakan **Python** untuk implementasi, **Tkinter** untuk GUI desktop, **CSV** untuk dataset dan hasil benchmark, `random.Random(seed)` untuk mengacak urutan **record asli** secara terulang, dan **Matplotlib** untuk grafik. [`SortingContext`](algorithms/strategy.py) menerapkan *Strategy Pattern* agar GUI dapat mengganti algoritma melalui antarmuka yang sama.

## BAB III — Perancangan, implementasi, dan pengujian

### 3.1 Studi kasus dan alur sistem

Studi kasus nomor 50 adalah pengurutan harga jual mobil bekas. Dataset berasal dari [Vehicle Dataset from CarDekho di Kaggle](https://www.kaggle.com/datasets/nehalbirla/vehicle-dataset-from-cardekho). Program membaca `dataset/cars.csv`, mengubah `selling_price` menjadi bilangan bulat, lalu menampilkan record sesuai hasil pengurutan. Pengguna memilih jumlah data, kondisi awal, arah, dan algoritma. GUI menampilkan tabel kendaraan serta waktu eksekusi, dan menyediakan tombol untuk membuka grafik perbandingan. Kedua algoritma diimplementasikan sendiri dan mengubah serta mengembalikan list input.

### 3.2 Cara menjalankan aplikasi

Dari akar repositori:

```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
python3 main.py
```

Tkinter harus tersedia pada instalasi Python/sistem. Pada Arch Linux, pasang paket sistem `tk` bila modul Tk tidak ditemukan; pada distro lain gunakan paket Tk yang sesuai. Untuk menghasilkan ulang benchmark/grafik dan menjalankan pengujian:

```bash
python3 benchmark_comparison.py
python3 -m unittest -v test_merge_sort.py
```

Benchmark menulis ulang `benchmark_comparison.csv`, `benchmark_comparison_summary.csv`, `benchmark_comparison_metadata.txt`, dan `grafik_perbandingan.png`. Angka baru dapat berbeda karena lingkungan dan waktu pengukuran berbeda.

### 3.3 Screenshot aplikasi

Empat screenshot Insertion Sort berikut diekstrak dari laporan PDF asli; screenshot Merge Sort berasal dari GUI yang lebih baru. Durasi pada tiap screenshot adalah **satu eksekusi GUI**, bukan rata-rata benchmark. Tampilan tombol pada screenshot lama dapat berbeda dari kode terkini.

| Konfigurasi | Screenshot |
|---|---|
| Insertion Sort, acak, ascending, n=1.000 | ![Insertion Sort acak ascending](screenshots/insertion_acak_ascending.png) |
| Insertion Sort, best case, ascending, n=1.000 | ![Insertion Sort best case ascending](screenshots/insertion_best_ascending.png) |
| Insertion Sort, worst case, ascending, n=1.000 | ![Insertion Sort worst case ascending](screenshots/insertion_worst_ascending.png) |
| Insertion Sort, acak, descending, n=1.000 | ![Insertion Sort acak descending](screenshots/insertion_acak_descending.png) |
| Merge Sort, acak, ascending, n=100 | ![Merge Sort acak ascending](screenshots/merge_sort_acak_ascending.png) |

### 3.4 Metode benchmark

Ukuran data: **100, 200, 400, 600, 800, 1.000**. Kondisi: Best Case, Acak, Worst Case, Hampir Terurut. Masing-masing kombinasi diulang **10 kali**, dengan input identik untuk kedua algoritma pada setiap trial: `6 × 4 × 10 × 2 = 480` pengukuran tervalidasi. Benchmark memakai ascending; descending dan harga duplikat diperiksa melalui unit test.

[`prepare_data`](utils/data_cases.py) mengambil n record dari dataset asli. Best Case mengurutkan sesuai arah; Worst Case membalik urutan itu; Acak menggunakan seed `42 + trial`; Hampir Terurut melakukan `max(1, n//20)` pertukaran elemen bersebelahan dari data terurut. Tidak dibuat record kendaraan sintetis. Fungsi `sort()` untuk **persiapan skenario** dan `sorted()` untuk **validasi** digunakan di luar timer, bukan sebagai implementasi dua algoritma utama. Salinan input, validasi, dan visualisasi juga di luar pengukuran.

Data mentah ada di [`benchmark_comparison.csv`](benchmark_comparison.csv), rata-rata di [`benchmark_comparison_summary.csv`](benchmark_comparison_summary.csv), dan rincian lingkungan/metode di [`benchmark_comparison_metadata.txt`](benchmark_comparison_metadata.txt). Tabel berikut menunjukkan **rata-rata 10 trial dalam milidetik**.

#### Best Case

| n | Insertion Sort (ms) | Merge Sort (ms) |
|---:|---:|---:|
| 100 | 0.0909 | 0.8319 |
| 200 | 0.1782 | 1.8245 |
| 400 | 0.4271 | 4.1877 |
| 600 | 0.5255 | 5.1329 |
| 800 | 0.6285 | 6.2022 |
| 1000 | 0.6613 | 6.7665 |

#### Acak

| n | Insertion Sort (ms) | Merge Sort (ms) |
|---:|---:|---:|
| 100 | 1.9687 | 1.1836 |
| 200 | 5.2449 | 1.7758 |
| 400 | 30.7990 | 5.0250 |
| 600 | 60.0320 | 6.9538 |
| 800 | 104.7056 | 8.5256 |
| 1000 | 209.9096 | 12.5782 |

#### Worst Case

| n | Insertion Sort (ms) | Merge Sort (ms) |
|---:|---:|---:|
| 100 | 4.4308 | 0.9660 |
| 200 | 13.8306 | 1.7690 |
| 400 | 62.0356 | 3.6218 |
| 600 | 123.8421 | 5.9798 |
| 800 | 190.7149 | 5.8233 |
| 1000 | 236.1168 | 6.7167 |

#### Hampir Terurut

| n | Insertion Sort (ms) | Merge Sort (ms) |
|---:|---:|---:|
| 100 | 0.0963 | 0.8642 |
| 200 | 0.1838 | 1.9080 |
| 400 | 0.3024 | 3.3413 |
| 600 | 0.5171 | 4.6258 |
| 800 | 0.5833 | 5.2772 |
| 1000 | 0.5448 | 4.7649 |


![Grafik perbandingan running time kedua algoritma pada empat kondisi data](grafik_perbandingan.png)

### 3.5 Analisis perbandingan

Pada **Best Case** dan **Hampir Terurut**, Insertion Sort lebih cepat untuk seluruh ukuran yang diuji karena pergeseran sedikit, sementara Merge Sort tetap membelah dan menggabungkan list. Pada n=1.000 Best Case, rata-ratanya sekitar **0,661 ms** versus **6,767 ms**. Pada **Acak** dan **Worst Case**, Merge Sort lebih cepat ketika pergeseran Insertion Sort meningkat; pada n=1.000 Acak, sekitar **209,910 ms** versus **12,578 ms**. Pola tersebut konsisten dengan analisis asimtotik, tetapi titik silang dan rasio waktu tidak universal. Harga duplikat, overhead Python, perangkat, serta variasi pengukuran memengaruhi hasil; grafik mendukung teori, bukan membuktikannya.

Hasil Insertion Sort lama di `benchmark_insertion.csv` berasal dari pengukuran terpisah dan **tidak dicampur** dalam perbandingan final. Ini menggantikan tabel 180 eksekusi dan keterangan “Merge Sort belum selesai” pada laporan PDF yang sudah tidak sesuai dengan keadaan proyek.

## BAB IV — Kesimpulan dan saran

### 4.1 Kesimpulan

Insertion Sort dan Merge Sort berhasil mengurutkan harga jual kendaraan secara ascending dan descending. Insertion Sort memiliki waktu `Θ(n)` pada best case serta `Θ(n²)` pada average/worst case, dengan ruang tambahan `Θ(1)`; Merge Sort memiliki waktu `Θ(n log n)` pada semua kasus dengan ruang tambahan `Θ(n)`. Pada benchmark proyek, Insertion Sort unggul untuk data terurut/hampir terurut, sedangkan Merge Sort unggul untuk data acak/terbalik pada ukuran besar. Pilihan algoritma perlu mempertimbangkan kondisi masukan dan kebutuhan memori.

### 4.2 Keterbatasan dan saran

Perbandingan empiris hanya memakai ascending, 10 trial per kombinasi, ukuran sampai 1.000, dan satu lingkungan eksekusi. Pengembangan berikutnya dapat mencakup seluruh dataset, pengukuran memori aktual, pengulangan pada perangkat lain, serta benchmark descending. Screenshot dari PDF dipertahankan sebagai dokumentasi historis dan tidak mewakili waktu rata-rata benchmark final.

## Referensi

1. *Deskripsi Tugas Besar Analisis Kompleksitas Algoritma*, Semester Ganjil 2026/2027, Telkom University; Bank Referensi Tugas Besar, soal nomor 50 (rujukan topik dan pasangan algoritma).
2. Nehalbirla, [*Vehicle Dataset from CarDekho*](https://www.kaggle.com/datasets/nehalbirla/vehicle-dataset-from-cardekho), Kaggle (sumber dataset).
3. Python Software Foundation, [dokumentasi `time.perf_counter()`](https://docs.python.org/3/library/time.html#time.perf_counter), [`random`](https://docs.python.org/3/library/random.html), dan [`tkinter`](https://docs.python.org/3/library/tkinter.html).
4. [Analisis Merge Sort dan benchmark anggota 2](docs/laporan_anggota_2.md); [catatan keputusan Strategy Pattern](docs/ADR-001-strategy-pattern.md) (dokumentasi internal).
