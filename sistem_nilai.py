# Mini Project 1 - Sistem Nilai Mahasiswa

# ====== INPUT DATA ======
nama = input("Masukkan nama mahasiswa: ")
n1 = float(input("Masukkan nilai 1: "))
n2 = float(input("Masukkan nilai 2: "))
n3 = float(input("Masukkan nilai 3: "))

# ====== SIMPAN KE FILE ======
with open("nilai.txt", "a") as file:
    file.write(f"{nama},{n1},{n2},{n3}\n")

print("\nData berhasil disimpan!\n")

# ====== BACA FILE & HITUNG RATA-RATA ======
print("Data Nilai Mahasiswa:")
with open("nilai.txt", "r") as file:
    for baris in file:
        data = baris.strip().split(",")
        nama = data[0]
        nilai1 = float(data[1])
        nilai2 = float(data[2])
        nilai3 = float(data[3])

        rata_rata = (nilai1 + nilai2 + nilai3) / 3

        print(f"Nama: {nama}")
        print(f"Rata-rata: {rata_rata:.2f}")
        print("-" * 20)
