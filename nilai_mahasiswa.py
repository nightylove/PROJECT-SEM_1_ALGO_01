nilai = []

def tambah_nilai():
    try:
        n = int(input("Masukkan nilai (0-100): "))
        if 0 <= n <= 100:
            nilai.append(n)
            print("Nilai berhasil ditambahkan.\n")
        else:
            print("Nilai harus antara 0 dan 100.\n")
    except ValueError:
        print("Input harus berupa angka.\n")

def tampil_nilai():
    if not nilai:
        print("Belum ada data nilai.\n")
    else:
        print("Daftar nilai mahasiswa:")
        for i, val in enumerate(nilai, start=1):  # Perbaikan: start=1, val bukan n
            print(f"{i}. {val}")
        print()

def hitung_rata():
    if not nilai:
        print("Belum ada data nilai.\n")
    else:
        rata = sum(nilai) / len(nilai)
        print(f"Rata-rata nilai: {rata:.2f}\n")

def menu():
    print("============ MENU NILAI MAHASISWA ===============")
    print("1. Tambah Nilai")
    print("2. Tampilkan Nilai")
    print("3. Hitung Rata-rata")
    print("4. Keluar")

def main():
    while True:
        menu()
        pilihan = input("Pilih menu: ")
        
        if pilihan == "1":
            tambah_nilai()      # Perbaikan: panggil fungsi yang benar
        elif pilihan == "2":
            tampil_nilai()      # Perbaikan: panggil tampil_nilai()
        elif pilihan == "3":
            hitung_rata()       # Perbaikan: panggil hitung_rata()
        elif pilihan == "4":
            print("Program selesai, Semoga bermanfaat TERIMAKASIH.")
            break
        else:
            print("Pilihan tidak valid.\n")

main()
