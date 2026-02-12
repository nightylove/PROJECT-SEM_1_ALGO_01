#sesi 4 mini project
with open("nilia_mahasiswa.txt", "w") as f:
    jumlah = int(input("Jumlah mahasiswa: "))
    for i in range(jumlah):
        nama = input("Nama mahasiswa:")
        t = float(input("Nilai Tugas: "))
        u = float(input("Nilai UTS: "))
        a = float(input("Nilai UAS: "))
        f.write(f"{nama},{t},{u},{a}\n")

print("========== REKAP NILAI ===========")
with open("nilai_mahasiswa.txt", "r")as f:
    for baris in f:
        nama, t, u, a, = baris.strip().split(",")
        rata = (float(t)+float(u)+float(a))/3
        status = "Lulus" if rata >= 65 else "Tidak Lulus"
        print(f"{nama}\t{rata:.2f}\t{status}")
