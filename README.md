# Sistem Rekap Presensi Mahasiswa

Program Python berbasis CLI (*Command Line Interface*) sederhana untuk mencatat, menyimpan, dan merekap persentase kehadiran mahasiswa secara otomatis. Program ini juga memfilter daftar mahasiswa yang memiliki persentase kehadiran di bawah batas kelulusan (**75%**).

![Python](https://img.shields.io/badge/Python-3.x-blue?logo=python&logoColor=white)

## Fitur Utama

- **Validasi Input Angka:** Memastikan input total pertemuan, jumlah mahasiswa, dan jumlah kehadiran berupa bilangan bulat valid sesuai batas minimum/maksimum.
- **Input Manual & Penyimpanan File:** Menambahkan data mahasiswa (NIM, Nama, Jumlah Hadir) ke file `presensi.txt` dengan mode *append* sehingga data sebelumnya tidak tertimpa.
- **Pembacaan File Tersimpan:** Membaca ulang seluruh data dari `presensi.txt` dengan penanganan aman jika file belum tersedia (`FileNotFoundError`).
- **Rekapitulasi Otomatis:**
  - Menghitung persentase kehadiran (dibulatkan 2 angka desimal).
  - Membatasi nilai hadir agar tidak melebihi total pertemuan saat proses rekap.
  - Menentukan status **LULUS** (≥ 75%) atau **TIDAK LULUS** (< 75%).
  - Menampilkan daftar khusus mahasiswa dengan kehadiran di bawah 75%.
  - Menangani kondisi data kosong dengan aman.

## Format Penyimpanan Data

Data disimpan di `presensi.txt` (encoding UTF-8) dengan pemisah tanda pipa (`|`):

```text
NIM|Nama|Jumlah_Hadir
```

Contoh isi `presensi.txt`:

```text
26084000001|Aurel|14
26084000004|Dimas|12
26084000010|Dandi|11
```

## Cara Menjalankan

1. Pastikan **Python 3** sudah terinstal.
2. Buka terminal di folder tempat file berada, lalu jalankan:

```bash
python "mini projek presensi.py"
```

3. Masukkan **total pertemuan** (minimal 1).
4. Pilih menu yang tersedia:
   - **`1`** — Input manual mahasiswa baru, simpan ke `presensi.txt`, lalu tampilkan rekap dari data yang baru diinput.
   - **`2`** — Baca seluruh data dari `presensi.txt` dan tampilkan hasil rekapitulasinya.

## Struktur Fungsi

| Fungsi | Tugas |
| :--- | :--- |
| `minta_angka(pertanyaan, min_angka, max_angka=None)` | Meminta dan memvalidasi input bilangan bulat dari pengguna. |
| `hitung_persen(hadir, total_pertemuan)` | Menghitung persentase kehadiran (2 desimal). |
| `simpan_ke_file(daftar_mhs)` | Menambahkan daftar data mahasiswa ke `presensi.txt`. |
| `baca_dari_file()` | Membaca dan mem-parsing data mahasiswa dari `presensi.txt`. |
| `tampilkan_rekap(daftar_mhs, total_pertemuan)` | Menampilkan hasil rekap dan daftar mahasiswa di bawah 75%. |

## Teknologi

- **Python 3** (hanya menggunakan *built-in library*, tanpa dependensi eksternal)[cite: 1].
