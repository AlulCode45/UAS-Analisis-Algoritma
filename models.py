import os
import json
from pathlib import Path

# Impor struktur data dan algoritma
from data_structures import StudentLinkedList
from algorithms import (
    quick_sort_by_name,
    quick_sort_by_absen,
    binary_search_by_name,
    binary_search_by_absen
)

class Student():
    # Class ini menyimpan data dasar siswa: nama, nomor absen, dan nilai.
    def __init__(self, nama, absen=0, grades=None):
        self.nama = nama
        self.absen = absen
        self.grades = grades if grades is not None else {}

    def getNama(self):
        return self.nama
    
    def getAbsen(self):
        return self.absen

    def getGrades(self):
        return self.grades

    def addGrade(self, subject, score):
        self.grades[subject] = score

    def removeGrade(self, subject):
        if subject in self.grades:
            del self.grades[subject]


class ClassRoom():
    # Class utama untuk mengelola data siswa dan absensi pada satu kelas.
    def __init__(self, namaKelas, students):
        self.namaKelas = namaKelas
        self.students = students  # Ini sekarang adalah StudentLinkedList

    def getNamaKelas(self):
        return self.namaKelas
    
    def getStudents(self):
        # Tampilkan data siswa dalam urutan abjad agar lebih mudah dibaca.
        if self.students.is_empty():
            print(color_text("\n⚠️  Belum ada siswa.\n", RED, bold=True))
            return
        
        # sortStudents membuat salinan data yang sudah diurutkan.
        sorted_students = self.sortStudents()
        rows = []
        # enumerate menghasilkan nomor tampilan baris pada tabel.
        for i, student in enumerate(sorted_students, 1):
            rows.append([str(i), str(student.getAbsen()), student.getNama()])
        
        # print_table diimpor atau dirujuk dari main, namun karena print_table adalah fungsi global di main
        # mari kita gunakan fungsi helper lokal di models, atau panggil dari main?
        # Tunggu! Di ProjectUTS.py, print_table digunakan di ClassRoom.getStudents dan getStudentOnListFile.
        # Jika print_table didefinisikan di main.py, kita bisa memindahkan print_table ke helper.py atau models.py!
        # Memindahkan print_table ke models.py atau util.py/helpers.py sangat logis.
        # Mari kita definisikan print_table di models.py atau helpers.py agar ClassRoom bisa memanggilnya secara langsung.
        # Menaruh print_table langsung di models.py sangat praktis dan menghindari circular import.
        # Mari kita letakkan print_table di models.py!
        # Dan ClassRoom bisa menggunakannya tanpa masalah.
        
        print_table(["No", "Nomor Absen", "Nama Siswa"], rows, f"DATA SISWA - {self.namaKelas}")

    def addStudent(self, student):
        # Tambah siswa, urutkan berdasarkan nama, perbarui nomor absen, lalu simpan.
        self.students.append(student)
        # Urutkan siswa secara case-insensitive.
        sorted_students = sorted(self.students.to_list(), key=lambda s: s.getNama().lower())

        # Perbarui nomor absen pada objek Student di memori.
        for idx, s in enumerate(sorted_students, 1):
            s.absen = idx

        # Simpan kembali daftar siswa yang sudah diurutkan dan diberi nomor.
        self.students.from_list(sorted_students)
        self.makeListFileStudents()
    
    def makeListFileStudents(self):
        """Simpan data siswa dengan urutan abjad dan nomor absen otomatis"""
        # Saat disimpan, absen dibuat ulang agar selalu berurutan mulai dari 1.
        sorted_students = sorted(self.students.to_list(), key=lambda s: s.getNama().lower())
        
        data = []
        # Data diubah ke bentuk list of dict agar mudah dibaca ulang dari JSON.
        for idx, student in enumerate(sorted_students, 1):
            data.append({
                "nama": student.getNama(),
                "absen": idx,
                "grades": student.getGrades()
            })
        
        # File kelas ditulis ulang setiap kali ada perubahan data siswa.
        with open(self.namaKelas + ".json", "w") as f:
            json.dump(data, f, indent=4)

    def getStudentOnListFile(self):
        # Fungsi ini masih ada untuk membaca file langsung, meski alur utama sudah auto-save.
        filename = self.namaKelas + ".json"
        if not os.path.exists(filename):
            print(color_text("⚠️  File data siswa belum ada.\n", RED, bold=True))
            return

        with open(filename, "r") as f:
            data = json.load(f)
            if not data:
                print(color_text("\n⚠️  Data siswa kosong.\n", RED, bold=True))
                return
            
            rows = []
            # Setiap item dari file ditampilkan dengan nomor baris.
            for i, student in enumerate(data, 1):
                rows.append([str(i), str(student["absen"]), student["nama"]])
            
            print_table(["No", "Nomor Absen", "Nama Siswa"], rows, f"DATA SISWA - {self.namaKelas} (dari File)")

    def importStudentsFromFile(self, filename):
        """Import nama siswa dari file, otomatis urutkan dan beri nomor absen"""
        # Path membantu pengecekan file tanpa bergantung pada string path mentah.
        path = Path(filename)
        if not path.exists():
            raise FileNotFoundError(f"File '{filename}' tidak ditemukan.")
        
        names = []
        
        if path.suffix.lower() == ".json":
            # File JSON bisa berbentuk list biasa atau dictionary dengan key students.
            with path.open("r", encoding="utf-8") as f:
                data = json.load(f)
            
            if isinstance(data, dict):
                # Jika JSON berisi dictionary, ambil daftar siswa dari key students.
                if isinstance(data.get("students"), list):
                    data = data["students"]
            
            # Loop ini mengekstrak nama dari string atau dictionary.
            for item in data if isinstance(data, list) else []:
                if isinstance(item, str):
                    name = item.strip()
                elif isinstance(item, dict):
                    name = str(item.get("nama", "")).strip()
                else:
                    name = ""
                
                if name:
                    names.append(name)
        else:
            # Jika bukan JSON, file dianggap teks dengan satu nama per baris.
            with path.open("r", encoding="utf-8") as f:
                for line in f:
                    name = line.strip()
                    if name:
                        names.append(name)
        
        unique_names = []
        seen = set()
        # Set dipakai agar nama duplikat tidak masuk dua kali.
        for name in names:
            key = name.lower()
            if key not in seen:
                seen.add(key)
                unique_names.append(name)
        
        # Nama diurutkan alfabet agar hasil impor langsung siap dipakai.
        unique_names.sort(key=lambda x: x.lower())
        
        # Setelah impor, data langsung dijadikan objek Student dan disimpan otomatis.
        self.students = StudentLinkedList()
        for idx, name in enumerate(unique_names):
            self.students.append(Student(name, idx + 1))
        
        self.makeListFileStudents()
        
        return self.students.size()

    def sortStudents(self):
        """Sort siswa menggunakan Quick Sort berdasarkan nama"""
        # Salinan digunakan supaya urutan asli di memori tidak berubah.
        students_copy = self.students.to_list()
        return quick_sort_by_name(students_copy)
    
    def sortStudentsByAbsen(self):
        """Sort siswa menggunakan Quick Sort berdasarkan nomor absen"""
        # Versi ini dipakai saat pencarian berdasarkan nomor urut.
        students_copy = self.students.to_list()
        return quick_sort_by_absen(students_copy)

    def findStudentByAbsen(self, absen):
        # Pencarian linear menggunakan penelusuran linked list.
        current = self.students.head
        while current:
            if current.data.getAbsen() == absen:
                return current.data
            current = current.next
        return None
    
    def searchStudentByName(self, nama):
        """
        Cari siswa berdasarkan nama menggunakan Binary Search
        Siswa harus sudah ter-sort terlebih dahulu!
        """
        # Data diurutkan dulu agar binary search bisa bekerja benar.
        sorted_students = self.sortStudents()
        return binary_search_by_name(sorted_students, nama)
    
    def searchStudentByAbsen(self, absen):
        """
        Cari siswa berdasarkan nomor absen menggunakan Binary Search
        Siswa harus sudah ter-sort berdasarkan absen terlebih dahulu!
        """
        # Data harus diurutkan berdasarkan absen sebelum binary search dijalankan.
        sorted_students = self.sortStudentsByAbsen()
        return binary_search_by_absen(sorted_students, absen)

    def saveAttendanceToFile(self, attendanceRecords):
        # Daftar objek Attendance diubah ke dictionary sebelum ditulis ke JSON.
        data = [
            {
                "nama": record.getStudent().getNama(),
                "absen": record.getStudent().getAbsen(),
                "date": record.getDate(),
                "status": record.getStatus(),
            }
            for record in attendanceRecords
        ]

        # File absensi dipisah per kelas agar data antar kelas tidak bercampur.
        with open(self.namaKelas + "_attendance.json", "w") as f:
            json.dump(data, f, indent=4)

    def getAttendanceOnListFile(self):
        # Fungsi ini membaca kembali absensi dari file JSON jika user ingin melihat arsip.
        filename = self.namaKelas + "_attendance.json"
        if not os.path.exists(filename):
            print(color_text("⚠️  File absensi belum ada.\n", RED, bold=True))
            return

        with open(filename, "r") as f:
            data = json.load(f)
            if not data:
                print(color_text("\n⚠️  Data absensi kosong.\n", RED, bold=True))
                return
            
            rows = []
            # Setiap record ditampilkan dengan nomor urut.
            for i, item in enumerate(data, 1):
                rows.append([str(i), item["date"], str(item["absen"]), item["nama"], item["status"]])
            
            print_table(["No", "Tanggal", "Absen", "Nama", "Status"], rows, f"DATA ABSENSI - {self.namaKelas} (dari File)")


class Attendance():
    # Class ini menyimpan satu catatan absensi untuk satu siswa pada satu tanggal.
    def __init__(self, student, date, status):
        self.student = student
        self.date = date
        self.status = status

    def getStudent(self):
        return self.student
    
    def getDate(self):
        return self.date

    def getStatus(self):
        return self.status


# ANSI Color Codes
RESET = "\033[0m"
BOLD = "\033[1m"
GREEN = "\033[92m"
YELLOW = "\033[93m"
RED = "\033[91m"
CYAN = "\033[96m"
BLUE = "\033[94m"
MAGENTA = "\033[95m"

def color_text(text, color, bold=False):
    style = BOLD if bold else ""
    return f"{style}{color}{text}{RESET}"

# Fungsi helper untuk menampilkan tabel dengan format rapi
def print_table(headers, rows, title=None):
    if title:
        print(color_text(f"\n{'='*80}", CYAN, bold=True))
        print(color_text(f"{title.center(80)}", CYAN, bold=True))
        print(color_text(f"{'='*80}", CYAN, bold=True))
    
    col_widths = []
    for i, header in enumerate(headers):
        max_width = len(str(header))
        for row in rows:
            if i < len(row):
                max_width = max(max_width, len(str(row[i])))
        col_widths.append(max_width)
    
    header_row = " | ".join(color_text(str(h).ljust(w), BLUE, bold=True) for h, w in zip(headers, col_widths))
    print(header_row)
    
    divider_len = sum(col_widths) + 3 * (len(headers) - 1)
    print(color_text("-" * divider_len, CYAN))
    
    for row in rows:
        row_str = " | ".join(
            (color_text(str(cell).ljust(w), GREEN, bold=True) if str(cell) == "Hadir" else
             color_text(str(cell).ljust(w), RED, bold=True) if str(cell) == "Alpa" else
             color_text(str(cell).ljust(w), YELLOW, bold=True) if str(cell) in ["Izin", "Sakit"] else
             str(cell).ljust(w))
            for cell, w in zip(row, col_widths)
        )
        print(row_str)
    
    print(color_text(f"{'='*80}\n", CYAN, bold=True))
