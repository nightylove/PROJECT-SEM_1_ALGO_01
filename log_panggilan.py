FILE_NAME = "buku_telepon.txt"

def tambah_kontak():
    nama = input("Masukkan nama: ")
    nomor = input("Masukkan nomor telepon: ")

    with open(FILE_NAME, "a") as file:
        file.write(f"{nama},{nomor}\n")

    print("✅ Kontak berhasil ditambahkan\n")

def tampilkan_kontak():
    try:
        with open(FILE_NAME, "r") as file:
            data = file.read()
            if data.strip() == "":
                print("⚠️ Buku telepon masih kosong\n")
            else:
                print("\n=== DAFTAR KONTAK ===")
                print(data)
    except FileNotFoundError:
        print("⚠️ File belum tersedia\n")

def cari_kontak():
    keyword = input("Masukkan nama yang dicari: ")
    ditemukan = False

    try:
        with open(FILE_NAME, "r") as file:
            for baris in file:
                if keyword.lower() in baris.lower():
                    print("📌 Kontak ditemukan:")
                    print(baris)
                    ditemukan = True

        if not ditemukan:
            print("❌ Kontak tidak ditemukan\n")

    except FileNotFoundError:
        print("⚠️ File belum tersedia\n")

def menu():
    while True:
        print("=== MENU BUKU TELEPON ===")
        print("1. Tambah Kontak")
        print("2. Tampilkan Semua Kontak")
        print("3. Cari Kontak")
        print("4. Keluar")

        pilihan = input("Pilih menu (1-4): ")

        if pilihan == "1":
            tambah_kontak()
        elif pilihan == "2":
            tampilkan_kontak()
        elif pilihan == "3":
            cari_kontak()
        elif pilihan == "4":
            print("👋 Program selesai")
            break
        else:
            print("❌ Pilihan tidak valid\n")

menu()
