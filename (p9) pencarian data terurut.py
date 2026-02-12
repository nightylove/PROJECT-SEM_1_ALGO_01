data = [2, 3, 5, 6, 8, 10, 17, 78, 90]
target = int(input("Masukkan angka yang dicari: "))

def binary_search(data, target):
    low = 0
    high = len(data) - 1

    while low <= high:
        mid = (low + high) // 2

        if data[mid] == target:
            return mid
        elif data[mid] < target:
            low = mid + 1
        else:
            high = mid - 1
    
    return -1        # ← ditempatkan di luar while (BENAR)

hasil = binary_search(data, target)

if hasil != -1:
    print("Data ditemukan pada indeks ke-", hasil)
else:
    print("Data tidak ditemukan")
