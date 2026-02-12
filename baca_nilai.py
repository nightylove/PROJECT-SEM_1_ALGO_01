# program baca nilai
with open('nilai.txt', 'w') as f:
    f.write('Andi,80,90,70\nBudi,85,75,95\nCici,90,88,92\n')

# Baca nilai
with open('nilai.txt', 'r') as f:
    for baris in f:
        data = baris.strip().split(',')  # strip hilangkan \n
        if len(data) == 4:  # Cek 4 kolom
            nama, a, b, c = data
            rata = (int(a) + int(b) + int(c)) / 3
            print(f"{nama}: Rata-rata {rata:.1f}")
