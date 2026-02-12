def hitung_rata_rata(nilai_list):
    """Hitung rata-rata 3 nilai."""
    if not nilai_list:
        return 0
    return sum(nilai_list) / len(nilai_list)

def tentukan_status(rata_rata):
    """Tentukan status lulus."""
    if rata_rata >= 70:
        return "Lulus"
    elif rata_rata >= 60:
        return "Remidi"
    else:
        return "Tidak Lulus"

def tambah_mahasiswa(data_mahasiswa):
    """Tambah 1 data mahasiswa ke list."""
    nama = input("Nama mahasiswa: ")
    nilai = []
    for i in range(3):
        while True:
            try:
                n = int(input(f"Nilai ke-{i+1} (0-100): "))
                if 0 <= n <= 100:
                    nilai.append(n)
                    break
                print("Nilai harus 0-100!")
            except ValueError:
                print("Masukkan angka!")
    
    rata_rata = hitung_rata_rata(nilai)
    status = tentukan_status(rata_rata)
    
    data_mahasiswa.append({
        'nama': nama,
        'nilai': nilai,
        'rata_rata': rata_rata,
        'status': status
    })
    print(f"✅ Data {nama} berhasil ditambahkan!")

def tampilkan_data(data_mahasiswa):
    """Tampilkan tabel semua mahasiswa."""
    if not data_mahasiswa:
        print("❌ Belum ada data mahasiswa!")
        return
    
    print("\n=== DATA NILAI MAHASISWA ===")
    print(f"{'No':<3} {'Nama':<15} {'N1':<4} {'N2':<4} {'N3':<4} {'Rata':<6} {'Status':<10}")
    print("-" * 50)
    
    for i, mhs in enumerate(data_mahasiswa, 1):
        print(f"{i:<3} {mhs['nama']:<15} {mhs['nilai'][0]:<4} {mhs['nilai'][1]:<4} {mhs['nilai'][2]:<4} "
              f"{mhs['rata_rata']:<6.1f} {mhs['status']:<10}")

def hitung_rata_rata_semua(data_mahasiswa):
    """Hitung rata-rata semua mahasiswa."""
    if not data_mahasiswa:
        print("❌ Belum ada data!")
        return
    
    total_rata = sum(mhs['rata_rata'] for mhs in data_mahasiswa)
    rata_keseluruhan = total_rata / len(data_mahasiswa)
    print(f"📊 Rata-rata keseluruhan: {rata_keseluruhan:.1f}")
    print(f"📈 Jumlah mahasiswa: {len(data_mahasiswa)}")
