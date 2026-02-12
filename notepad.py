# Mini Project 2 - Simple Notepad

FILE_NAME = "catatan.txt"

while True:
    print("\n=== SIMPLE NOTEPAD ===")
    print("1. Tambah Catatan")
    print("2. Tampilkan Catatan")
    print("3. Cari Kata")
    print("4. Keluar")

    pilihan = input("Pilih menu (1-4): ")

    # ====== TAMBAH CATATAN ======
    if pilihan == "1":
        catatan = input("Tulis catatan: ")
        with open(FILE_NAME, "a") as file:
            file.write(catatan + "\n")
        print("Catatan berhasil disimpan!")

    # ====== TAMPILKAN CATATAN ======
    elif pilihan == "2":
        print("\n--- Isi Catatan ---")
        try:
            with open(FILE_NAME, "r") as file:
                isi = file.read()
                if isi.strip() == "":
                    print("(Catatan masih kosong)")
                else:
                    print(isi)
        except FileNotFoundError:
            print("Belum ada catatan.")

    # ====== CARI KATA ======
    elif pilihan == "3":
        kata = input("Masukkan kata yang dicari: ")
        ditemukan = False
        try:
            with open(FILE_NAME, "r") as file:
                for baris in file:
                    if kata.lower() in baris.lower():
                        print(baris.strip())
                        ditemukan = True
            if not ditemukan:
                print("Kata tidak ditemukan.")
        except FileNotFoundError:
            print("File catatan belum ada.")

    # ====== KELUAR ======
    elif pilihan == "4":
        print("Program selesai. Terima kasih!")
        break

    else:
        print("Pilihan tidak valid!")
