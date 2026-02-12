def rata2(data):
    return sum(data) / len(data)

def status_lulus(rata):
    if rata >= 75:
        return "Lulus"
    else:
        return "Tidak Lulus"

def cari_tertinggi(data):
    return max(data)

import utils

mahasiswa = []
nilai = []

n = int(input("Masukkan jumlah mahasiswa: "))

for i in range(n):
    nama = input(f"Nama mahasiswa ke-{i+1}: ")
    nilai_mhs = float(input("Nilai: "))

    mahasiswa.append(nama)
    nilai.append(nilai_mhs)

# Proses data
rata = utils.rata2(nilai)
status = utils.status_lulus(rata)
tertinggi = utils.cari_tertinggi(nilai)

# Cetak tabel rekap
print("\n=== TABEL REKAP NILAI MAHASISWA ===")
print("No | Nama       | Nilai")
print("-" * 30)

for i in range(n):
    print(f"{i+1:<3}| {mahasiswa[i]:<10} | {nilai[i]}")

print("-" * 30)
print("Rata-rata     :", rata)
print("Status Kelulusan:", status)
print("Nilai Tertinggi:", tertinggi)
