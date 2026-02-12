#PROJECT PENGELOLAAN NILAI MAHASISWA
from utils import tambah_mahasiswa, tampilkan_data, hitung_rata_rata_semua

def main():
    data_mahasiswa = []
    
    while True:
        print("\n=== MENU PENGELOLA NILAI MAHASISWA ===")
        print("1. Tambah Nilai Mahasiswa")
        print("2. Tampilkan Seluruh Nilai Mahasiswa")
        print("3. Rata-rata Nilai Mahasiswa")
        print("4. Keluar")
        print(f"   [Saat ini: {len(data_mahasiswa)} mahasiswa]")
        
        pilihan = input("\nPilih menu (1-4): ")
        
        if pilihan == '1':
            tambah_mahasiswa(data_mahasiswa)
        elif pilihan == '2':
            tampilkan_data(data_mahasiswa)
        elif pilihan == '3':
            hitung_rata_rata_semua(data_mahasiswa)
        elif pilihan == '4':
            print("👋 Terima kasih!")
            break
        else:
            print("❌ Pilihan salah!")

if __name__ == "__main__":
    main()
