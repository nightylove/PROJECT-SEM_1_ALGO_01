# =====================================
# PROJECT FILE I/O - SISTEM NILAI
# =====================================

FILE_NAME = "nilai.txt"

while True:
    print("\n=== SISTEM NILAI MAHASISWA ===")
    print("1. Tambah Data Nilai")
    print("2. Tampilkan Data Nilai")
    print("3. Keluar")

    pilihan = input("Pilih menu (1-3): ")

    # ====== MENU 1: TAMBAH DATA ======
    if pilihan == "1":
        nama = input("Masukkan nama mahasiswa: ")
        n1 = float(input("Masukkan nilai 1: "))
        n2 = float(input("Masukkan nilai 2: "))
        n3 = float(input("Masukkan nilai 3: "))

        with open(FILE_NAME, "a") as file:
            file.write(f"{nama},{n1},{n2},{n3}\n")

        print("Data nilai berhasil disimpan!")

    # ====== MENU 2: TAMPILKAN DATA ======
    elif pilihan == "2":
        print("\n--- Data Nilai Mahasiswa ---")
        try:
            with open(FILE_NAME, "r") as file:
                for baris in file:
                    data = baris.strip().split(",")
                    nama = data[0]
                    n1 = float(data[1])
                    n2 = float(data[2])
                    n3 = float(data[3])

                    rata_rata = (n1 + n2 + n3) / 3

                    print(f"Nama       : {nama}")
                    print(f"Rata-rata  : {rata_rata:.2f}")
                    print("-" * 30)
        except FileNotFoundError:
            print("Data belum tersedia.")

    # ====== MENU 3: KELUAR ======
    elif pilihan == "3":
        print("Program selesai. Terima kasih!")
        break

    else:
        print("Pilihan tidak valid!")
