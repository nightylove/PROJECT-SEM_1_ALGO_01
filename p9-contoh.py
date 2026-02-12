def bubble_sort(data):
    for i in range(len(data) - 1):
        for j in range(len(data) - i - 1):
            if data[j] > data[j + 1]:
                data[j], data[j + 1] = data[j + 1], data[j]
    return data


def binary_search(data, target):
    low, high = 0, len(data) - 1

    while low <= high:
        mid = (low + high) // 2
        if data[mid] == target:
            return mid
        elif data[mid] < target:
            low = mid + 1
        else:
            high = mid - 1

    return -1


# Program utama
n = int(input("Masukkan jumlah data: "))
data = []

for i in range(n):
    x = int(input(f"Data ke-{i+1}: "))
    data.append(x)

print("\nData sebelum diurutkan:", data)

data = bubble_sort(data)
print("Data setelah diurutkan:", data)

target = int(input("\nMasukkan angka yang ingin dicari: "))
posisi = binary_search(data, target)

if posisi != -1:
    print(f"Data {target} ditemukan pada indeks ke-{posisi}")
else:
    print("Data tidak ditemukan")
