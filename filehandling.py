FILE_BUKU = "buku.txt"

def tambah_buku():
    judul = input("Judul buku: ")
    penulis = input("Penulis: ")
    with open(FILE_BUKU, "a") as file:
        print("Buku ditambahkan")

def lihat_buku():
    try:
        with open(FILE_BUKU, "r") as file:
            data = file.readlines()
        for i, baris in enumerate(data, 1):
            judul, penulis = baris.strip().split("|")
            print(f"{i}, {judul} - {penulis}")
    except FileExistsError:
        print("File belum ada")
def cari_buku():
    keyword = input("Cari judul: ").lower()
    ditemukan = False

    try:
        with open(FILE_BUKU, "r") as file:
            for baris in file:
                judul, penulis = baris.strip().split("|")
                if keyword in judul.lower():
                    print(judul, "-", penulis)
                    ditemukan = True
        if not ditemukan:
            print("Buku tidak ditemukan")
    except FileNotFoundError:
        print("File belum ada")

while True:
    print("\nMENU BUKU")
    print("1. Tambah buku")
    print("2. Lihat buku")
    print("3. Cari buku")
    print("4. Keluar")

    pilih = input("Pilih menu: ")

    if pilih == "1":
       tambah_buku()
    elif pilih == "2":
        lihat_buku()
    elif pilih == "3":
        cari_buku()
    elif pilih == "4":
        print("Program selesai")
        break
    else:
        print("Pilihan salah")
        