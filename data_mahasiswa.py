#Program pengelolaan data mahasiswa berbasis file
#RAHMADI SUBAGIO

def tambah_data():
    nama = input("Masukkan Nama Mahasiswa: ")
    nilai = input("Masukkan Nilai Mahasiswa: ")

    with open ("data_mahasiswa.txt", "a") as file:
        file.write(f"{nama},{nilai}\n")

    print("Data berhasil di simpan.\n")

def baca_data():
    data = []

    try:

        with open("data_mahasiswa.txt","r") as file:
            for baris in file:
                nama, nilai = baris.strip().split(",")
                data.append((nama,int(nilai)))

    except FileNotFoundError:
        pass

    return data 

def tampilkan_tabel(data):
    print("\n{:<5} {:<20} {:<10}".format("No", "Nama", "Nilai"))
    print("-" * 37)

    for i, d in enumerate(data,start=1):
       print("{:<5} {:<20} {:<10}".format(i, d[0], d[1]))
       print()
       
def cari_data():
    data = baca_data()
    if not data:
        print("Data kosong\n")
        return
    nama_cari = input("Masukkan nama yang dicari: ")
    for d in data:
        if d[0].lower() == nama_cari.lower():
         print(f"Data ditemukan: {d[0]} - {d[1]}\n")
         return
    print("Data tidak ditemukan.\n")

def urutkan_data():
    data = baca_data()
    if not data:
        print("Data kosong.\n")
        return
    print("Urutkan data berdasarkan:")
    print("1. Nama (A-Z)")
    print("2. Nilai terbesar")

    pilihan = input("Pilih (1/2): ")

    if pilihan == "1":
        for i in range(len(data)):
            for j in range(i + 1, len(data)):
                if data[i][0].lower() > data[j][0].lower():
                    data[i], data[j] = data[j], data[i]
        print("\nDATA DIURUTKAN BERDASARKAN NAMA (A-Z)")
    
    elif pilihan == "2":
        for i in range(len(data)):
            for j in range(i + 1, len(data)):
                if data[i][1] < data[j][1]:
                    data[i], data[j] = data[j], data[i]
        
        print("\nDATA DIURUTKAN BERDASARKAN NILAI TERBESAR")

    else:

        print("Pilihan tidak valid.\n")
        return
    
    tampilkan_tabel(data)
        
def menu():
    print("=== MENU DATA MAHASISWA ===")
    print("1. Tambah Data") 
    print("2. Cari Data")
    print("3. Urutkan Data")
    print("4. Keluar")

def main():
    while True:
    
        menu()
        pilihan = input("Pilih menu: ")

        if pilihan == "1":
            tambah_data()

        elif pilihan == "2":
            cari_data()

        elif pilihan == "3":
            urutkan_data()

        elif pilihan == "4":
            print("Program selesai.")
            
            break
     
        else:
            print("Pilihan tidak valid.\n")


main()
