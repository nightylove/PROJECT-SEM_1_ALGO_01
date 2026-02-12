import math
from turtle import *

# Fungsi pembentuk koordinat hati (sumbu X)
def hearta(k):
    return 15 * math.sin(k) ** 3

# Fungsi pembentuk koordinat hati (sumbu Y)
def heartb(k):
    return 12 * math.cos(k) - 5 * math.cos(2 * k) - 2 * math.cos(3 * k) - math.cos(4 * k)

speed(20)              # Kecepatan maksimum
bgcolor("black")      # Latar belakang hitam
color("red")          # Warna garis merah
penup()               # Mengangkat pena
goto(0, -50)          # Posisi awal gambar
pendown()             # Menurunkan pena

# Menggambar bentuk hati
for i in range(6000):
    goto(hearta(i) * 20, heartb(i) * 20)

# Menambahkan tulisan
penup()
goto(0, -200)         # Posisi tulisan
pendown()
color("pink")        # Warna teks
write(
    "I LOVE YOU SELVIRA",
    align="center",
    font=("Arial", 24, "bold")
)

done()
