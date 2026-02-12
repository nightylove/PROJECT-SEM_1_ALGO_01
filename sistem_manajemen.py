FILE_NAME = "nilai_mahasiswa.txt"

def tambah_data():
    nama = input("Nama Mahasiswa: ")
    nilai1 = input("Nilai 1: ")
    nilai2 = input("Nilai 2: ")
    nilai3 = input("Nilai 3: ")

    with open(FILE_NAME, "a") as file:
        file.write(f"{nama},{nilai1},{nilai2},{nilai3}\n")

    print("✅ Data berhasil ditambahkan\n")

def tampilkan_data():
    try:
        with open(FILE_NAME, "r") as file:
            data = file.read()
            if data.strip() == "":
                print("⚠️ Data masih kosong\n")
            else:
                print("\n=== DATA NILAI MAHASISWA ===")
                print(data)
    except FileNotFoundError:
        print("⚠️ File belum tersedia\n")

def cari_data():
    keyword = input("Masukkan nama yang dicari: ")
    ditemukan = False

    try:
        with open(FILE_NAME, "r") as file:
            for baris in file:
                if keyword.lower() in baris.lower():
                    print("📌 Data ditemukan:")
                    print(baris)
                    ditemukan = True

        if not ditemukan:
            print("❌ Data tidak ditemukan\n")

    except FileNotFoundError:
        print("⚠️ File belum tersedia\n")

def menu():
    while True:
        print("=== MENU SISTEM NILAI ===")
        print("1. Tambah Data")
        print("2. Tampilkan Semua Data")
        print("3. Cari Data")
        print("4. Keluar")

        pilihan = input("Pilih menu (1-4): ")

        if pilihan == "1":
            tambah_data()
        elif pilihan == "2":
            tampilkan_data()
        elif pilihan == "3":
            cari_data()
        elif pilihan == "4":
            print("👋 Program selesai")
            break
        else:
            print("❌ Pilihan tidak valid\n")

menu()
