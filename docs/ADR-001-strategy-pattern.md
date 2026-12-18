# ADR-001: Memisahkan pemilihan algoritma dari GUI

- **Status:** Diterapkan
- **Context:** GUI awal memanggil `insertion_sort` langsung. Menambahkan Merge Sort dengan cabang khusus di setiap bagian GUI akan menduplikasi logika pengujian dan menyulitkan penambahan algoritma.
- **Decision:** Gunakan `SortingStrategy` sebagai antarmuka abstrak, `InsertionSortStrategy` dan `MergeSortStrategy` sebagai pembungkus fungsi yang sudah ada, serta `SortingContext` untuk memilih strategi. GUI memanggil `context.sort` melalui `measure_time` yang sama.
- **Alternatives:** (1) `if/else` langsung di GUI: lebih pendek, tetapi pemilihan dan eksekusi bercampur. (2) Dictionary nama-ke-fungsi: sederhana, tetapi tidak memperlihatkan pola Strategy yang diwajibkan tugas.
- **Consequences:** GUI tidak perlu mengetahui detail algoritma; perubahan strategi cukup melalui `set_strategy`. Ada tambahan beberapa kelas dan pemanggilan method dalam timer GUI, sedangkan benchmark perbandingan memakai fungsi algoritma langsung untuk menjaga pengukuran setara.

Catatan: sesuaikan penomoran dan format dokumen ini jika format resmi dosen berbeda.
