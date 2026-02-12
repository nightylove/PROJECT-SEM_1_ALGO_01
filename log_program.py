#program log_program
from datetime import datetime

def tulis_log(pesan):
    waktu = datetime.now().strftime("[%H:%M]")
    with open("log.txt", "a") as f:   # mode 'a' untuk menambah baris
        f.write(f"{waktu} {pesan}\n")

# Program dijalankanA
tulis_log("Program dijalankan")

# Contoh aktivitas pengguna
tulis_log("Data baru ditambahkan")

# Program selesai
tulis_log("Program selesai")
