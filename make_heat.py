import math
from turtle import *
import time

# Matikan animasi agar super cepat
tracer(0, 0)

# Fungsi pembentuk hati
def hearta(k):
    return 15 * math.sin(k) ** 3

def heartb(k):
    return 12 * math.cos(k) - 5 * math.cos(2 * k) - 2 * math.cos(3 * k) - math.cos(4 * k)

speed(0)
bgcolor("black")

# Fungsi gambar hati
def draw_heart():
    color("red")
    penup()
    goto(0, -50)
    pendown()
    for i in range(6000):
        goto(hearta(i) * 20, heartb(i) * 20)

# Warna teks berkedip
colors = ["red", "yellow", "pink", "white", "purple", "cyan"]

while True:
    clear()
    bgcolor("black")

    draw_heart()

    penup()
    goto(0, -200)
    pendown()

    for c in colors:
        color(c)
        write(
            "I LOVE YOU SELVIRA",
            align="center",
            font=("Arial", 26, "bold")
        )
        update()          # Refresh layar
        time.sleep(0.15)  # Kedip lebih cepat
        undo()            # Hapus tulisan saja
