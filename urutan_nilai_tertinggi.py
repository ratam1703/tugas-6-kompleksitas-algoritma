# Data mahasiswa
students = [
    ("Andi", 78),
    ("Budi", 65),
    ("Citra", 85),
    ("Dewi", 72),
    ("Eka", 90)
]

# Fungsi Quick Sort
def quick_sort(arr):
    if len(arr) <= 1:
        return arr
    
    pivot = arr[len(arr) // 2]
    left = [x for x in arr if x[1] > pivot[1]]   # perbedaan di sini: pakai ">" agar urut menurun
    middle = [x for x in arr if x[1] == pivot[1]]
    right = [x for x in arr if x[1] < pivot[1]]
    
    return quick_sort(left) + middle + quick_sort(right)


# Jalankan Quick Sort
sorted_students = quick_sort(students)

print("Urutan Nilai dari TERTINGGI ke TERENDAH (Quick Sort):")
for name, score in sorted_students:
    print(f"{name}: {score}")
