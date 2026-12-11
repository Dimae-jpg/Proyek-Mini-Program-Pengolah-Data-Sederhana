NAMA_FILE = "presensi.txt"
BATAS_LULUS = 75.0


def minta_angka(pertanyaan, min_angka, max_angka=None):
    while True:
        try:
            angka = int(input(pertanyaan))
            if angka < min_angka:
                print(f"Angka tidak boleh kurang dari {min_angka}!")
            elif max_angka is not None and angka > max_angka:
                print(f"Angka tidak boleh lebih dari {max_angka}!")
            else:
                return angka
        except ValueError:
            print("Input salah! Harap masukkan angka saja.")


def hitung_persen(hadir, total_pertemuan):
    if total_pertemuan <= 0:
        return 0.0
    return round((hadir / total_pertemuan) * 100, 2)


def simpan_ke_file(daftar_mhs):
    with open(NAMA_FILE, mode="a", encoding="utf-8") as file:
        for mhs in daftar_mhs:
            file.write(f"{mhs['nim']}|{mhs['nama']}|{mhs['hadir']}\n")


def baca_dari_file():
    daftar = []
    try:
        with open(NAMA_FILE, mode="r", encoding="utf-8") as file:
            for baris in file:
                kolom = baris.strip().split("|")
                if len(kolom) == 3:
                    daftar.append({
                        "nim": kolom[0],
                        "nama": kolom[1],
                        "hadir": int(kolom[2])
                    })
    except FileNotFoundError:
        pass
    return daftar


def tampilkan_rekap(daftar_mhs, total_pertemuan):
    if len(daftar_mhs) == 0:
        print("\nData mahasiswa kosong, tidak ada yang direkap.")
        return

    bawah_75 = []

    print("\n--- HASIL REKAPITULASI ---")
    for mhs in daftar_mhs:
        # Batasi jika data hadir dari file ternyata lebih besar dari total_pertemuan
        hadir_valid = mhs["hadir"] if mhs["hadir"] <= total_pertemuan else total_pertemuan
        persen = hitung_persen(hadir_valid, total_pertemuan)
        status = "LULUS" if persen >= BATAS_LULUS else "TIDAK LULUS"

        print(f"{mhs['nim']} - {mhs['nama']}: {persen}% ({status})")

        if persen < BATAS_LULUS:
            bawah_75.append({
                "nim": mhs["nim"],
                "nama": mhs["nama"],
                "persen": persen
            })

    print(f"\n--- MAHASISWA DI BAWAH {BATAS_LULUS}% ---")
    if len(bawah_75) == 0:
        print("Nihil (semua mahasiswa lulus).")
    else:
        for mhs in bawah_75:
            print(f"- {mhs['nim']} | {mhs['nama']} ({mhs['persen']}%)")


# ================= PROGRAM UTAMA =================
print("=== SISTEM REKAP PRESENSI MAHASISWA ===")
total_pertemuan = minta_angka("Masukkan total pertemuan (minimal 1): ", 1)

print("\nPilih Menu:")
print("1. Input manual mahasiswa")
print("2. Baca dokumen presensi.txt")
pilihan = input("Masukkan pilihan (1/2): ")

if pilihan == "1":
    jumlah_mhs = minta_angka("Masukkan jumlah mahasiswa: ", 0)
    data_baru = []

    for i in range(jumlah_mhs):
        print(f"\nData Mahasiswa ke-{i + 1}:")
        nim = input("  NIM : ")
        nama = input("  Nama : ")
        hadir = minta_angka(f"  Jumlah hadir (0-{total_pertemuan}): ", 0, total_pertemuan)

        data_baru.append({
            "nim": nim,
            "nama": nama,
            "hadir": hadir
        })

    if len(data_baru) > 0:
        simpan_ke_file(data_baru)
        print(f"\n[Info] {len(data_baru)} data berhasil ditambahkan ke '{NAMA_FILE}'.")

    # tampilkan hasil rekap dari data yang baru diinput
    tampilkan_rekap(data_baru, total_pertemuan)

elif pilihan == "2":
    data_tersimpan = baca_dari_file()
    tampilkan_rekap(data_tersimpan, total_pertemuan)

else:
    print("Pilihan tidak valid!")