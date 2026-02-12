def tampil_menu():
    print("\n=== MENU ===")
    print("1. Tambah Nama")
    print("2. Lihat Nama")
    print("3. Keluar")

while True:
    tampil_menu()
    pilihan = input("Pilih menu: ")

    if pilihan == "1":
        nama = input("Masukkan nama: ")
        file = open("data.txt", "a")
        file.write(nama + "\n")
        file.close()
        print("Data berhasil disimpan!")

    elif pilihan == "2":
        print("\nDaftar Nama:")
        file = open("data.txt", "r")
        for baris in file:
            print("-", baris.strip())
        file.close()

    elif pilihan == "3":
        print("Program selesai.")
        break

    else:
        print("Pilihan tidak valid!")
