# ============= SORTING ALGORITHM =============
# Bagian ini berisi algoritma pengurutan siswa berdasarkan nama dan nomor absen.
def quick_sort_by_name(students, low=None, high=None):
    """
    Quick Sort algoritma untuk sorting siswa berdasarkan nama
    Time Complexity: O(n log n) average, O(n²) worst case
    Space Complexity: O(log n)
    """
    # Jika posisi awal belum diberikan, mulai dari indeks pertama.
    if low is None:
        low = 0
    # Jika posisi akhir belum diberikan, pakai indeks terakhir.
    if high is None:
        high = len(students) - 1
    
    # Rekursi berhenti jika rentang data tinggal satu elemen atau tidak valid.
    if low < high:
        pivot_index = partition_by_name(students, low, high)
        quick_sort_by_name(students, low, pivot_index - 1)
        quick_sort_by_name(students, pivot_index + 1, high)
    
    return students


def partition_by_name(students, low, high):
    """Helper function untuk quick sort berdasarkan nama"""
    # Pivot adalah elemen acuan untuk memisahkan data yang lebih kecil dan lebih besar.
    pivot = students[high]
    i = low - 1
    
    # Setiap elemen dibandingkan dengan pivot satu per satu.
    for j in range(low, high):
        if students[j].getNama().lower() < pivot.getNama().lower():
            i += 1
            students[i], students[j] = students[j], students[i]
    
    students[i + 1], students[high] = students[high], students[i + 1]
    return i + 1


def quick_sort_by_absen(students, low=None, high=None):
    """
    Quick Sort algoritma untuk sorting siswa berdasarkan nomor absen
    Time Complexity: O(n log n) average, O(n²) worst case
    Space Complexity: O(log n)
    """
    if low is None:
        low = 0
    # Sama seperti sorting nama, high dipakai sebagai batas akhir proses.
    if high is None:
        high = len(students) - 1
    
    # Hanya lanjut jika masih ada lebih dari satu data yang perlu dipecah.
    if low < high:
        pivot_index = partition_by_absen(students, low, high)
        quick_sort_by_absen(students, low, pivot_index - 1)
        quick_sort_by_absen(students, pivot_index + 1, high)
    
    return students


def partition_by_absen(students, low, high):
    """Helper function untuk quick sort berdasarkan nomor absen"""
    # Pivot absen dipakai untuk menentukan urutan kiri dan kanan.
    pivot = students[high]
    i = low - 1
    
    # Loop ini memindahkan absen yang lebih kecil ke sisi kiri pivot.
    for j in range(low, high):
        if students[j].getAbsen() < pivot.getAbsen():
            i += 1
            students[i], students[j] = students[j], students[i]
    
    students[i + 1], students[high] = students[high], students[i + 1]
    return i + 1


# ============= SEARCHING ALGORITHM =============
# Bagian ini berisi algoritma pencarian siswa secara efisien menggunakan binary search.
def binary_search_by_name(students, target_name):
    """
    Binary Search algoritma untuk mencari siswa berdasarkan nama
    Memerlukan data yang sudah terurut!
    Time Complexity: O(log n)
    Space Complexity: O(1)
    
    Returns: Student object atau None jika tidak ditemukan
    """
    # left dan right adalah batas area pencarian aktif.
    left, right = 0, len(students) - 1
    target_lower = target_name.lower()
    
    # Binary search terus membelah data selama batas kiri belum melewati kanan.
    while left <= right:
        mid = (left + right) // 2
        mid_name = students[mid].getNama().lower()
        
        if mid_name == target_lower:
            return students[mid]
        elif mid_name < target_lower:
            left = mid + 1
        else:
            right = mid - 1
    
    return None


def binary_search_by_absen(students, target_absen):
    """
    Binary Search algoritma untuk mencari siswa berdasarkan nomor absen
    Memerlukan data yang sudah terurut berdasarkan nomor absen!
    Time Complexity: O(log n)
    Space Complexity: O(1)
    
    Returns: Student object atau None jika tidak ditemukan
    """
    # Pencarian ini bekerja pada data yang sudah terurut berdasarkan absen.
    left, right = 0, len(students) - 1
    
    # Ketika left > right, artinya data target tidak ada.
    while left <= right:
        mid = (left + right) // 2
        mid_absen = students[mid].getAbsen()
        
        if mid_absen == target_absen:
            return students[mid]
        elif mid_absen < target_absen:
            left = mid + 1
        else:
            right = mid - 1
    
    return None
