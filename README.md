# CSP Pembagian Kelompok Mahasiswa

## Deskripsi Proyek

Proyek ini adalah implementasi dari masalah Constraint Satisfaction Problem (CSP) untuk pembagian kelompok mahasiswa. Program ini menggunakan tiga algoritma pencarian untuk menemukan solusi yang memenuhi semua constraint yang diberikan.

## Masalah

Ada 5 mahasiswa: Ani, Budi, Citra, Dedi, dan Eka yang perlu dibagi ke dalam 2 kelompok: K1 dan K2.

### Constraint
1. Ani dan Budi tidak boleh satu kelompok.
2. Citra dan Dedi harus satu kelompok.
3. Eka tidak boleh sendirian (minimal ada satu orang lain di kelompok yang sama).
4. Setiap kelompok minimal harus memiliki 2 orang.

## Algoritma yang Digunakan

### 1. Backtracking dengan MRV dan Forward Checking
- **MRV (Minimum Remaining Values)**: Memilih variabel dengan domain terkecil terlebih dahulu.
- **Forward Checking**: Mengurangi domain variabel yang belum ditugaskan berdasarkan assignment saat ini untuk mendeteksi konflik lebih awal.

### 2. Hill Climbing
- Algoritma local search yang memulai dari assignment acak dan bergerak ke tetangga dengan jumlah pelanggaran constraint paling sedikit.
- Berhenti jika menemukan solusi atau terjebak di local maximum.

### 3. Simulated Annealing
- Algoritma local search probabilistik yang menerima perubahan buruk dengan probabilitas tertentu berdasarkan suhu (temperature).
- Suhu berkurang seiring iterasi untuk mengurangi penerimaan perubahan buruk.

## Cara Menjalankan

1. Pastikan Python 3 terinstall di sistem Anda.
2. Jalankan script dengan perintah:
   ```
   python csp_group_assignment.py
   ```
3. Program akan menampilkan menu pilihan algoritma:
   - 1: Backtracking dengan MRV dan Forward Checking
   - 2: Hill Climbing
   - 3: Simulated Annealing
   - 4: Keluar
4. Masukkan pilihan (1/2/3/4) dan tekan Enter.
5. Program akan menjalankan algoritma yang dipilih dan menampilkan hasilnya.
6. Anda bisa memilih algoritma lain tanpa keluar dari program.

## Contoh Output

```
=== CSP: Pembagian Kelompok Mahasiswa ===
Variabel: ['Ani', 'Budi', 'Citra', 'Dedi', 'Eka']
Domain: ['K1', 'K2']
Constraint:
1. Ani dan Budi tidak boleh satu kelompok
2. Citra dan Dedi harus satu kelompok
3. Eka tidak boleh sendirian
4. Setiap kelompok minimal 2 orang

Pilih algoritma:
1. Backtracking dengan MRV dan Forward Checking
2. Local Search: Hill Climbing
3. Local Search: Simulated Annealing
4. Keluar
Masukkan pilihan (1/2/3/4): 1

--- Backtracking dengan MRV dan Forward Checking ---
Solusi ditemukan:
  Ani: K1
  Budi: K2
  Citra: K1
  Dedi: K1
  Eka: K2
```

## Dependensi

- Python 3.x
- Modul standar: `random`, `math`

Tidak ada dependensi eksternal yang diperlukan.

## Penjelasan Kode

- `students`: List mahasiswa.
- `groups`: List kelompok.
- Fungsi `constraint_1` sampai `constraint_4`: Mengecek masing-masing constraint.
- `is_valid`: Mengecek apakah assignment memenuhi semua constraint.
- `solve_with_backtracking`: Implementasi backtracking.
- `hill_climbing`: Implementasi hill climbing.
- `simulated_annealing`: Implementasi simulated annealing.
- Bagian eksekusi: Menu interaktif untuk memilih algoritma.

## Catatan

- Backtracking menjamin solusi jika ada, tetapi bisa lambat untuk masalah besar.
- Hill Climbing dan Simulated Annealing adalah heuristic dan tidak menjamin solusi optimal, tetapi lebih cepat.
- Jika tidak ada solusi, program akan memberitahu.</content>
<parameter name="filePath">c:\Kuliah\Semester 5\Intelegensi Buatan\Tubes\README.md