# Draft laporan anggota 2 — bagian C rekursif, D, E

## C. Deskripsi Algoritma Rekursif (Merge Sort)

**Input size:** n, jumlah record mobil. **Basic operation:** perbandingan `selling_price` antara kepala dua sublist. **Base case:** list berukuran 0 atau 1 dikembalikan tanpa penggabungan. `merge_sort` membelah list, mengurutkan dua bagian secara rekursif, lalu menggabungkan; pada harga sama cabang kiri dipilih dahulu (`<=` untuk ascending, `>=` untuk descending), sehingga stabil. Fungsi mengubah dan mengembalikan list asal agar kompatibel dengan Insertion Sort. Tidak menggunakan `sorted()` untuk pengurutan algoritma; `sorted()` hanya referensi validasi.

Untuk n pangkat dua, recurrence waktu `T(n)=2T(n/2)+Θ(n)`, `T(1)=Θ(1)`. Substitusi/recursion tree memiliki log₂ n tingkat, masing-masing melakukan Θ(n) kerja gabung, sehingga `T(n)=Θ(n log n)`. Untuk maksimum perbandingan, `C(n)=2C(n/2)+n−1`, `C(1)=0`; penyelesaiannya `C(n)=n log₂ n−n+1`. Itu **batas maksimum**, bukan jumlah pasti pada setiap input. Pada input sudah terurut, penggabungan dapat berhenti setelah satu sisi habis sehingga perbandingan aktual lebih sedikit. Best, average, dan worst case waktu tetap Θ(n log n) untuk implementasi ini karena pembelahan dan penyalinan sublist terjadi pada semua kasus.

Slicing dan list `merged` memberi auxiliary space puncak Θ(n), ditambah stack rekursi Θ(log n). Penyalinan list oleh `measure_time` berada di luar timer dan merupakan ruang terpisah Θ(n). Rumus perbandingan maksimum di atas mengasumsikan pembelahan seimbang dan n pangkat dua; n lain mengikuti batas asimtotik yang sama.

## D. Grafik Running Time dan Pembahasan

Grafik: `grafik_perbandingan.png`. Sumber data: `benchmark_comparison.csv` (480 pengukuran tervalidasi), ringkasan: `benchmark_comparison_summary.csv`. Semua angka di bawah adalah rata-rata 10 trial pada perangkat yang sama; unit milidetik. Kondisi hampir terurut menggunakan `max(1, n//20)` pertukaran tetangga dengan seed `42 + trial`. Benchmark ascending; pengujian descending ada di unit test. Spesifikasi perangkat/Python dan waktu eksekusi disimpan di `benchmark_comparison_metadata.txt`. Angka laptop anggota 1 tidak dicampurkan.

![Grafik perbandingan running time Insertion Sort dan Merge Sort](../grafik_perbandingan.png)

### Best Case

| n | Insertion Sort (ms) | Merge Sort (ms) | Rasio Insertion/Merge |
|---:|---:|---:|---:|
| 100 | 0.0909 | 0.8319 | 0.11× |
| 200 | 0.1782 | 1.8245 | 0.10× |
| 400 | 0.4271 | 4.1877 | 0.10× |
| 600 | 0.5255 | 5.1329 | 0.10× |
| 800 | 0.6285 | 6.2022 | 0.10× |
| 1000 | 0.6613 | 6.7665 | 0.10× |

### Acak

| n | Insertion Sort (ms) | Merge Sort (ms) | Rasio Insertion/Merge |
|---:|---:|---:|---:|
| 100 | 1.9687 | 1.1836 | 1.66× |
| 200 | 5.2449 | 1.7758 | 2.95× |
| 400 | 30.7990 | 5.0250 | 6.13× |
| 600 | 60.0320 | 6.9538 | 8.63× |
| 800 | 104.7056 | 8.5256 | 12.28× |
| 1000 | 209.9096 | 12.5782 | 16.69× |

### Worst Case

| n | Insertion Sort (ms) | Merge Sort (ms) | Rasio Insertion/Merge |
|---:|---:|---:|---:|
| 100 | 4.4308 | 0.9660 | 4.59× |
| 200 | 13.8306 | 1.7690 | 7.82× |
| 400 | 62.0356 | 3.6218 | 17.13× |
| 600 | 123.8421 | 5.9798 | 20.71× |
| 800 | 190.7149 | 5.8233 | 32.75× |
| 1000 | 236.1168 | 6.7167 | 35.15× |

### Hampir Terurut

| n | Insertion Sort (ms) | Merge Sort (ms) | Rasio Insertion/Merge |
|---:|---:|---:|---:|
| 100 | 0.0963 | 0.8642 | 0.11× |
| 200 | 0.1838 | 1.9080 | 0.10× |
| 400 | 0.3024 | 3.3413 | 0.09× |
| 600 | 0.5171 | 4.6258 | 0.11× |
| 800 | 0.5833 | 5.2772 | 0.11× |
| 1000 | 0.5448 | 4.7649 | 0.11× |

Pada Best Case dan Hampir Terurut, Insertion Sort lebih cepat pada rentang ukuran yang diuji karena pergeseran sedikit dan overhead rekursi/alokasi Merge Sort. Pada Acak dan Worst Case, Merge Sort lebih cepat pada ukuran besar, konsisten dengan pertumbuhan Θ(n log n) dibanding Θ(n²). Titik silang dan rasio bukan konstanta universal; dipengaruhi implementasi Python, perangkat, dan variasi pengukuran. Harga duplikat serta definisi kondisi memengaruhi jumlah perbandingan aktual. Grafik mendukung teori, tetapi bukan pembuktian matematis.

### Screenshot integrasi GUI

Gambar berikut diambil dari GUI nyata pada display virtual: Merge Sort, 100 mobil acak, ascending. Waktu yang tampil adalah satu eksekusi GUI, **bukan** rata-rata benchmark pada tabel.

![GUI setelah pengurutan Merge Sort](screenshot_gui_merge_sort.png)

## E. Kesimpulan

Kedua algoritma benar untuk ascending, descending, dan harga duplikat; Merge Sort stabil dan sesuai kontrak benchmark/GUI. Pada dataset dan perangkat yang diuji, Merge Sort unggul untuk data acak dan terbalik pada n besar, sementara Insertion Sort unggul untuk data terurut/hampir terurut. Pemilihan algoritma dipisah dari GUI dengan Strategy Pattern. Keterbatasan: benchmark final hanya ascending, 10 trial per kombinasi, dan satu lingkungan eksekusi. Uji GUI otomatis pada display virtual lulus 16/16 kombinasi dan jendela grafik terbuka; penilaian tampilan serta screenshot tetap perlu dilakukan manual pada sistem dengan Tk.

**Pekerjaan penggabungan laporan:** masukkan bagian ini ke dokumen Word anggota 1 dan tambahkan screenshot GUI sesuai format resmi dosen. Dokumen Word anggota 1 dan ketentuan resmi belum tersedia di workspace, sehingga penggabungan final belum dapat diverifikasi.

