data = [64, 34, 25, 12, 22, 11, 90]
print("Data sebelum diurutkan:", data)

def bubble_sort(data):
    n = len(data)
    for i in range(n-1):
        for j in range(0, n-i-1):
            if data[j] > data[j+1]:
                data[j], data[j+1] = data[j+1], data[j]

bubble_sort(data)
print("Data setelah diurutkan:", data)