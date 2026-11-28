# Rincian Kode yang Ditampilkan per Anggota

Bagian ini menjelaskan pembagian materi kode yang akan ditampilkan oleh setiap anggota Tim 3 saat presentasi. Setiap anggota bertanggung jawab menjelaskan modul sesuai dengan branch yang telah dikerjakan, disertai alasan pemilihan kode dan materi pendukung pada slide presentasi.

---

## 1. Anggota 1 – Integrasi
**Branch:** `tim3/feat-integrasi`

### Kode yang Ditampilkan
- Fungsi `tick` pada `main.py`, yang mencakup:
  - Pergerakan waktu.
  - Pembaruan delay.
  - Pengurutan ulang jadwal.
  - Penggambaran ulang tampilan.
- Blok integrasi Tim 3 pada `transport_system.py`.

### Alasan Pemilihan
Menunjukkan bagaimana seluruh modul Tim 3 terhubung dengan sistem Tim 1 dan Tim 2. Bagian ini penting karena memperlihatkan proses integrasi antarmodul dalam sistem transportasi.

### Pelengkap Slide
- Diagram alur integrasi antarmodul.
- Jumlah total pengujian (tes integrasi) yang berhasil atau lolos.

---

## 2. Anggota 2 – Tree
**Branch:** `tim3/feat-tree`

### Kode yang Ditampilkan
- Kelas `ZoneNode`.
- Fungsi `tambah_anak`, menggunakan konsep pointer:
  - `first_child` sebagai pointer anak pertama.
  - `next_sibling` sebagai pointer saudara berikutnya.
- Fungsi `cetak_tree` menggunakan algoritma DFS (Depth-First Search).

### Alasan Pemilihan
Merupakan implementasi inti dari struktur data Multi-way Tree. Struktur ini digunakan untuk merepresentasikan hierarki zona kota dan menghasilkan tampilan **City Zone Tree View**.

### Pelengkap Slide
- Tangkapan layar City Zone Tree View.
- Diagram struktur pointer Tree (First Child – Next Sibling).

---

## 3. Anggota 3 – Data dan BFS
**Branch:** `tim3/feat-data-bfs`

### Kode yang Ditampilkan
- Fungsi `cari_koridor_halte` berbasis BFS (Breadth-First Search) pada `traversal.py` untuk menemukan seluruh koridor yang melewati suatu sub-halte.
- Fungsi pencarian rute antarzona atau antarkoridor.
- Contoh data pada `isi_data`, cukup tampilkan 2–3 koridor sebagai gambaran format data, tidak perlu menampilkan seluruh daftar rute.

### Alasan Pemilihan
Fokus utama penilaian adalah logika proses traversal dan pencarian menggunakan BFS, bukan banyaknya data koridor yang dimasukkan.

### Pelengkap Slide
- Tabel ringkasan data koridor simulasi.

---

## 4. Anggota 4 – Heap
**Branch:** `tim3/feat-heap`

### Kode yang Ditampilkan
- Kelas `MinHeap`.
- Metode:
  - `push()` – memasukkan elemen ke dalam heap.
  - `pop()` – mengambil elemen dengan prioritas tertinggi (ETA terkecil).
  - `_naik()` – proses heapify-up.
  - `_turun()` – proses heapify-down.

**Catatan:** Tidak perlu menampilkan kode pewarnaan tabel.

### Alasan Pemilihan
MinHeap merupakan inti dari proses pengurutan armada berdasarkan ETA (Estimated Time of Arrival) tercepat. Struktur ini memungkinkan jadwal armada diurutkan secara efisien.

### Pelengkap Slide
- Tangkapan layar Sorted Dynamic Schedule Matrix.
- Diagram MinHeap dalam bentuk representasi array dan pohon biner.

---

## 5. Anggota 5 – Armada
**Branch:** `tim3/feat-armada`

### Kode yang Ditampilkan
- Kelas `FleetBus`, yang memiliki atribut:
  - Jarak tempuh.
  - Kecepatan rata-rata.
  - Jam keberangkatan.
  - Delay (keterlambatan).
- Fungsi `hitung_eta`.
- Fungsi `update_delay` pada `schedule.py`, yang memanggil `MinHeap` untuk melakukan pengurutan ulang jadwal armada.

### Alasan Pemilihan
Perhitungan ETA dan pembaruan delay merupakan bagian utama dari sistem penjadwalan dinamis. Modul ini menghubungkan data armada dengan struktur data MinHeap untuk menghasilkan urutan jadwal berdasarkan estimasi waktu kedatangan.

### Pelengkap Slide
- Diagram rumus perhitungan ETA.

---

## Catatan untuk Presentasi

Setiap anggota diharapkan:
1. Menampilkan kode inti sesuai dengan pembagian tugas masing-masing.
2. Menjelaskan fungsi dan cara kerja algoritma atau struktur data yang digunakan.
3. Menunjukkan hasil implementasi melalui screenshot atau visualisasi.
4. Menjelaskan hubungan modul yang dikerjakan dengan keseluruhan sistem.
5. Menghindari penayangan kode yang terlalu panjang dan tidak berkaitan langsung dengan inti implementasi.

**Tujuan utama:** Memastikan setiap anggota dapat menjelaskan implementasi, konsep struktur data dan algoritma, serta kontribusi modulnya terhadap sistem transportasi secara keseluruhan.
