def bubble_sort(data):
    n = len(data)
    for i in range(n - 1):
        for j in range(0, n - i - 1):
            if data[j] > data[j + 1]:
                data[j], data[j + 1] = data[j + 1], data[j]
    return data


def linear_search(data, target):
    for i in range(len(data)):
        if data[i] == target:
            return i
    return -1


nilai = [80, 65, 90, 75, 70, 85]
print("Data nilai:", nilai)

print("\n1. Urutkan nilai")
print("2. Cari nilai")
pilihan = int(input("Pilih menu: "))

if pilihan == 1:
    bubble_sort(nilai)
    print("Data nilai terurut:", nilai)

elif pilihan == 2:
    cari = int(input("Masukkan nilai yang dicari: "))
    posisi = linear_search(nilai, cari)
    if posisi != -1:
        print("Nilai ditemukan di indeks ke-", posisi)
    else:
        print("Nilai tidak ditemukan")

else:
    print("Pilihan tidak valid")
