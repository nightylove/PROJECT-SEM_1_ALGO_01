file = open("file private_Rhmdy.txt", "w")
file.write("Ini file biodata_beliau.\n")
file.write("File I/O sedang dipelajari.\n")
file.write("Nama    : Rahmadi Subagio\n")
file.write("Jurusan : Teknik Informatika\n")
file.write("Dosen   : Yudi Herdiana,S.T,M.T.\n")
file.write("Matkul  : Algoritma & Pemrograman\n")
file.write("Semester: 1\n")
file.close()


#Latihan 2 – Membaca seluruh isi file

file = open("file private_Rhmdy.txt", "r")
isi = file.read()
print(isi)
file.close()


#latihan 3-membaca perbaris
with open("file private_Rhmdy.txt", "r") as f:
    for baris in f:
        print(">>", baris.strip())


#Latihan 4 – Append ke file

with open("file private_Rhmdy.txt", "a") as f:
    f.write("Baris tambahan.\n")




#latihan 5 validasi tambahan 
with open("log_update.txt", "a") as f:
    from datetime import datetime
    f.write(f"[time] File info.txt diperbarui.\n")

    
