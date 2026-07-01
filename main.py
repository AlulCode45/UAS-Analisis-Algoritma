import os
import sys
from datetime import datetime
from pathlib import Path
import json

# Impor struktur data dan models
from data_structures import StudentLinkedList, Queue, Stack
from models import (
    Student, ClassRoom, Attendance, print_table,
    color_text, RESET, BOLD, GREEN, YELLOW, RED, CYAN, BLUE, MAGENTA
)

def banner():
    banner_text = r"""
$$$$$$\  $$\                                               $$\ $$\   $$\          
$$  __$$\ $$ |                                              \__|$$ | $$  |         
$$ /  $$ |$$$$$$$\   $$$$$$$\  $$$$$$\  $$$$$$$\   $$$$$$$\ $$\ $$ |$$  /$$\   $$\ 
$$$$$$$$ |$$  __$$\ $$  _____|$$  __$$\ $$  __$$\ $$  _____|$$ |$$$$$  / $$ |  $$ |
$$  __$$ |$$ |  $$ |\$$$$$$\  $$$$$$$$ |$$ |  $$ |\$$$$$$\  $$ |$$  $$<  $$ |  $$ |
$$ |  $$ |$$ |  $$ | \____$$\ $$   ____|$$ |  $$ | \____$$\ $$ |$$ |\$$\ $$ |  $$ |
$$ |  $$ |$$$$$$$  |$$$$$$$  |\$$$$$$$\ $$ |  $$ |$$$$$$$  |$$ |$$ | \$$\\$$$$$$  |
\__|  \__|\_______/ \_______/  \_______|\__|  \__|\_______/ \__|\__|  \__|\______/ """
    print(color_text(banner_text, MAGENTA, bold=True))


APP_DATA_DIR = "app-data"
CLASSES_FILE = os.path.join(APP_DATA_DIR, "classes.json")


# Blok ini mengelola folder data aplikasi dan daftar kelas yang disimpan ke JSON.
def ensure_app_data_dir():
    """Pastikan folder app-data dan file classes.json ada"""
    # Folder dibuat lebih dulu supaya file JSON punya lokasi penyimpanan yang jelas.
    if not os.path.exists(APP_DATA_DIR):
        os.makedirs(APP_DATA_DIR)
    
    if not os.path.exists(CLASSES_FILE):
        with open(CLASSES_FILE, "w") as f:
            json.dump({"classes": []}, f, indent=4)


def load_classes():
    """Baca daftar kelas dari file JSON"""
    ensure_app_data_dir()
    
    # Kalau file belum ada, kembalikan data kosong agar program tetap aman.
    if not os.path.exists(CLASSES_FILE):
        return []
    
    # json.load mengubah isi file menjadi struktur data Python.
    with open(CLASSES_FILE, "r") as f:
        data = json.load(f)
        return data.get("classes", [])


def save_classes(classes):
    """Simpan daftar kelas ke file JSON"""
    ensure_app_data_dir()
    
    # File ditulis ulang supaya daftar kelas selalu up to date.
    with open(CLASSES_FILE, "w") as f:
        json.dump({"classes": classes}, f, indent=4)


def add_new_class(nama_kelas):
    """Tambah kelas baru"""
    classes = load_classes()
    
    # Loop ini mencegah kelas baru punya nama yang sama dengan kelas lama.
    for cls in classes:
        if cls["nama"].lower() == nama_kelas.lower():
            return False
    
    classes.append({
        "nama": nama_kelas,
        "created_at": datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    })
    save_classes(classes)
    return True


def display_classes():
    """Tampilkan daftar kelas yang tersedia"""
    classes = load_classes()
    
    # Jika belum ada kelas, fungsi berhenti setelah memberi pesan.
    if not classes:
        print(color_text("\n⚠️  Belum ada kelas tersimpan.\n", YELLOW, bold=True))
        return []
    
    rows = []
    # enumerate dipakai supaya output punya nomor urut yang rapi.
    for i, cls in enumerate(classes, 1):
        rows.append([str(i), cls['nama'], cls['created_at']])
    
    print_table(["No", "Nama Kelas", "Dibuat"], rows, "DAFTAR KELAS")
    
    return classes


def manage_classes_menu():
    """Menu untuk memilih atau membuat kelas baru"""
    # Menu ini menjadi pintu awal sebelum masuk ke pengelolaan absensi.
    while True:
        print(color_text("\n=== Kelola Kelas ===", BLUE, bold=True))
        classes = display_classes()
        
        if classes:
            # User bisa memilih kelas yang sudah ada atau membuat kelas baru.
            print(f"\n{color_text('0', YELLOW, bold=True)}. Kembali ke menu utama")
            print(f"{color_text(str(len(classes) + 1), YELLOW, bold=True)}. Buat kelas baru")
            
            try:
                # Input angka dipakai supaya pilihan menu mudah diproses.
                pilihan = int(input(color_text("Pilih kelas atau buat baru: ", YELLOW)))
                
                if pilihan == 0:
                    return None
                elif 1 <= pilihan <= len(classes):
                    return classes[pilihan - 1]["nama"]
                elif pilihan == len(classes) + 1:
                    return create_new_class_menu()
                else:
                    print(color_text("⚠️  Pilihan tidak valid.", RED, bold=True))
            except ValueError:
                # ValueError muncul jika user mengetik teks, bukan angka.
                print(color_text("⚠️  Input harus berupa angka.", RED, bold=True))
        else:
            # Kalau belum ada kelas, user diarahkan membuat kelas pertama.
            print(color_text("\nBuat kelas pertama Anda.", YELLOW, bold=True))
            return create_new_class_menu()


def create_new_class_menu():
    """Menu untuk membuat kelas baru"""
    nama_kelas = input(color_text("Nama kelas baru: ", YELLOW)).strip()
    
    # Nama kelas kosong tidak diterima.
    if not nama_kelas:
        print(color_text("⚠️  Nama kelas tidak boleh kosong.", RED, bold=True))
        return None
    
    if add_new_class(nama_kelas):
        print(color_text(f"✓ Kelas '{nama_kelas}' berhasil dibuat!", GREEN, bold=True))
        return nama_kelas
    else:
        print(color_text(f"⚠️  Kelas '{nama_kelas}' sudah ada.", RED, bold=True))
        return None


def load_classroom_data(nama_kelas):
    """Load data siswa dari file JSON kelas"""
    # Data siswa dipulihkan dari file agar kelas tetap tersimpan antar sesi.
    filename = nama_kelas + ".json"
    students = StudentLinkedList()
    
    if not os.path.exists(filename):
        return students
    
    try:
        with open(filename, "r") as f:
            data = json.load(f)
            # Setiap record diubah kembali menjadi objek Student.
            for item in data:
                grades = item.get("grades", {})
                students.append(Student(item["nama"], item["absen"], grades))
    except (json.JSONDecodeError, KeyError):
        # Jika file tidak valid, program tetap jalan dengan data kosong.
        pass
    
    return students


def load_attendance_data(nama_kelas):
    """Load data absensi dari file JSON kelas"""
    # Data absensi juga dipulihkan dari file JSON kelas terkait.
    filename = nama_kelas + "_attendance.json"
    attendance_records = []
    
    if not os.path.exists(filename):
        return attendance_records
    
    try:
        with open(filename, "r") as f:
            data = json.load(f)
            # Setiap item diubah kembali menjadi objek Attendance.
            for item in data:
                student = Student(item["nama"], item["absen"])
                attendance_records.append(Attendance(student, item["date"], item["status"]))
    except (json.JSONDecodeError, KeyError):
        # Jika isi file rusak, data yang gagal dibaca diabaikan.
        pass
    
    return attendance_records


def search_attendance_by_name(attendance_records, target_name):
    """Cari data absensi berdasarkan nama siswa"""
    # Pencarian absensi dilakukan dengan membandingkan nama pada seluruh record.
    results = []
    target_lower = target_name.lower()
    
    # Satu siswa bisa punya banyak catatan, jadi semua yang cocok dikumpulkan.
    for record in attendance_records:
        if record.getStudent().getNama().lower() == target_lower:
            results.append(record)
    
    return results


def manage_grades_menu(classroom):
    """Menu untuk mengelola nilai siswa"""
    undo_stack = Stack()
    
    while True:
        print(color_text(f"\n=== Kelola Nilai Siswa - {classroom.getNamaKelas()} ===", BLUE, bold=True))
        if classroom.students.is_empty():
            print(color_text("⚠️  Belum ada siswa di kelas ini.\n", RED, bold=True))
            return
            
        classroom.getStudents()
        print("Pilihan Menu:")
        print(f"{color_text('1', YELLOW, bold=True)}. Tambah/Ubah Nilai Siswa")
        print(f"{color_text('2', YELLOW, bold=True)}. Hapus Nilai Siswa")
        print(f"{color_text('U', YELLOW, bold=True)}. Undo Aksi Terakhir")
        print(f"{color_text('0', YELLOW, bold=True)}. Kembali ke Menu Absensi")
        
        pilihan = input(color_text("Pilih menu: ", YELLOW)).strip().upper()
        
        if pilihan == "0":
            break
            
        elif pilihan == "1":
            print("\nCari siswa penerima nilai:")
            print(f"{color_text('1', YELLOW, bold=True)}. Berdasarkan Nama")
            print(f"{color_text('2', YELLOW, bold=True)}. Berdasarkan Nomor Absen")
            search_method = input(color_text("Pilih (1/2): ", YELLOW)).strip()
            
            student = None
            if search_method == "1":
                nama_cari = input(color_text("Nama siswa: ", YELLOW)).strip()
                if not nama_cari:
                    print(color_text("⚠️  Nama tidak boleh kosong.", RED, bold=True))
                    continue
                student = classroom.searchStudentByName(nama_cari)
            elif search_method == "2":
                try:
                    absen_cari = int(input(color_text("Nomor absen siswa: ", YELLOW)))
                    student = classroom.searchStudentByAbsen(absen_cari)
                except ValueError:
                    print(color_text("⚠️  Nomor absen harus berupa angka.", RED, bold=True))
                    continue
            else:
                print(color_text("⚠️  Pilihan tidak valid.", RED, bold=True))
                continue
                
            if student is None:
                print(color_text("⚠️  Siswa tidak ditemukan.", RED, bold=True))
                continue
                
            print(f"\nSiswa terpilih: {color_text(student.getNama(), CYAN, bold=True)} (Absen: {student.getAbsen()})")
            print("Nilai saat ini:", student.getGrades())
            
            subject = input(color_text("Masukkan nama komponen nilai (contoh: UTS, UAS, Tugas 1): ", YELLOW)).strip()
            if not subject:
                print(color_text("⚠️  Komponen nilai tidak boleh kosong.", RED, bold=True))
                continue
                
            try:
                score = float(input(color_text(f"Masukkan nilai untuk '{subject}' (0-100): ", YELLOW)))
                if not (0 <= score <= 100):
                    print(color_text("⚠️  Nilai harus di antara 0 dan 100.", RED, bold=True))
                    continue
            except ValueError:
                print(color_text("⚠️  Nilai harus berupa angka.", RED, bold=True))
                continue
                
            # Simpan nilai lama untuk Undo
            old_score = student.getGrades().get(subject)
            student.addGrade(subject, score)
            classroom.makeListFileStudents()
            
            undo_stack.push({
                "type": "grade_add",
                "student": student,
                "subject": subject,
                "old_score": old_score
            })
            print(color_text(f"✓ Nilai '{subject}' untuk {student.getNama()} berhasil disimpan/diperbarui.", GREEN, bold=True))
            
        elif pilihan == "2":
            print("\nCari siswa yang nilainya ingin dihapus:")
            print(f"{color_text('1', YELLOW, bold=True)}. Berdasarkan Nama")
            print(f"{color_text('2', YELLOW, bold=True)}. Berdasarkan Nomor Absen")
            search_method = input(color_text("Pilih (1/2): ", YELLOW)).strip()
            
            student = None
            if search_method == "1":
                nama_cari = input(color_text("Nama siswa: ", YELLOW)).strip()
                if not nama_cari:
                    print(color_text("⚠️  Nama tidak boleh kosong.", RED, bold=True))
                    continue
                student = classroom.searchStudentByName(nama_cari)
            elif search_method == "2":
                try:
                    absen_cari = int(input(color_text("Nomor absen siswa: ", YELLOW)))
                    student = classroom.searchStudentByAbsen(absen_cari)
                except ValueError:
                    print(color_text("⚠️  Nomor absen harus berupa angka.", RED, bold=True))
                    continue
            else:
                print(color_text("⚠️  Pilihan tidak valid.", RED, bold=True))
                continue
                
            if student is None:
                print(color_text("⚠️  Siswa tidak ditemukan.", RED, bold=True))
                continue
                
            print(f"\nSiswa terpilih: {color_text(student.getNama(), CYAN, bold=True)} (Absen: {student.getAbsen()})")
            print("Nilai saat ini:", student.getGrades())
            
            if not student.getGrades():
                print(color_text("⚠️  Siswa ini belum memiliki nilai.", RED, bold=True))
                continue
                
            subject = input(color_text("Masukkan nama komponen nilai yang ingin dihapus: ", YELLOW)).strip()
            if subject not in student.getGrades():
                print(color_text(f"⚠️  Komponen nilai '{subject}' tidak ditemukan.", RED, bold=True))
                continue
                
            # Simpan nilai lama untuk Undo
            old_score = student.getGrades()[subject]
            student.removeGrade(subject)
            classroom.makeListFileStudents()
            
            undo_stack.push({
                "type": "grade_delete",
                "student": student,
                "subject": subject,
                "old_score": old_score
            })
            print(color_text(f"✓ Komponen nilai '{subject}' untuk {student.getNama()} berhasil dihapus.", GREEN, bold=True))
            
        elif pilihan == "U":
            if undo_stack.is_empty():
                print(color_text("⚠️  Tidak ada aksi nilai yang dapat dibatalkan.", RED, bold=True))
            else:
                last_action = undo_stack.pop()
                student = last_action["student"]
                subject = last_action["subject"]
                old_score = last_action["old_score"]
                
                if last_action["type"] == "grade_add":
                    if old_score is None:
                        student.removeGrade(subject)
                        print(color_text(f"✓ Undo Berhasil: Nilai '{subject}' untuk {student.getNama()} telah dihapus.", GREEN, bold=True))
                    else:
                        student.addGrade(subject, old_score)
                        print(color_text(f"✓ Undo Berhasil: Nilai '{subject}' untuk {student.getNama()} dikembalikan ke {old_score}.", GREEN, bold=True))
                elif last_action["type"] == "grade_delete":
                    student.addGrade(subject, old_score)
                    print(color_text(f"✓ Undo Berhasil: Nilai '{subject}' = {old_score} untuk {student.getNama()} dikembalikan.", GREEN, bold=True))
                    
                classroom.makeListFileStudents()
        else:
            print(color_text("⚠️  Pilihan menu tidak valid.", RED, bold=True))


def print_report_menu(classroom, attendance_records):
    """Menu untuk mencetak laporan kelas (layar/file)"""
    if classroom.students.is_empty():
        print(color_text("⚠️  Belum ada siswa di kelas ini.\n", RED, bold=True))
        return
        
    students = classroom.sortStudentsByAbsen()
    
    # Hitung total pertemuan unik dari attendance_records
    unique_dates = set(r.getDate() for r in attendance_records)
    total_meetings = len(unique_dates)
    
    rows = []
    for s in students:
        # Hitung kehadiran
        present_count = sum(1 for r in attendance_records 
                            if r.getStudent().getNama().lower() == s.getNama().lower() 
                            and r.getStatus() == "Hadir")
        attendance_percent = f"{(present_count / total_meetings * 100):.1f}%" if total_meetings > 0 else "100.0%"
        
        # Hitung rata-rata nilai
        grades = s.getGrades()
        if grades:
            avg_grade = sum(grades.values()) / len(grades)
            avg_grade_str = f"{avg_grade:.2f}"
            grades_detail = ", ".join(f"{k}: {v}" for k, v in grades.items())
        else:
            avg_grade_str = "-"
            grades_detail = "-"
            
        rows.append([
            str(s.getAbsen()),
            s.getNama(),
            f"{present_count}/{total_meetings} ({attendance_percent})",
            avg_grade_str,
            grades_detail
        ])
        
    headers = ["No. Absen", "Nama Siswa", "Kehadiran (Presentase)", "Rata-rata Nilai", "Detail Nilai"]
    title = f"LAPORAN PERKEMBANGAN KELAS - {classroom.getNamaKelas()}"
    
    print("\nFormat Cetak Report:")
    print(f"{color_text('1', YELLOW, bold=True)}. Tampilkan di Terminal")
    print(f"{color_text('2', YELLOW, bold=True)}. Ekspor ke File Teks")
    pilihan = input(color_text("Pilih (1/2): ", YELLOW)).strip()
    
    if pilihan == "1":
        print_table(headers, rows, title)
    elif pilihan == "2":
        filename = f"{classroom.getNamaKelas()}_report.txt"
        try:
            with open(filename, "w", encoding="utf-8") as f:
                f.write("=" * 80 + "\n")
                f.write(title.center(80) + "\n")
                f.write(f"Tanggal Cetak: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}\n")
                f.write("=" * 80 + "\n\n")
                
                # Manual formatting for the text file to be neat
                col_widths = [10, 25, 25, 15, 40]
                header_row = " | ".join(str(h).ljust(w) for h, w in zip(headers, col_widths))
                f.write(header_row + "\n")
                f.write("-" * len(header_row) + "\n")
                
                for r in rows:
                    row_str = " | ".join(str(cell).ljust(w) for cell, w in zip(r, col_widths))
                    f.write(row_str + "\n")
                    
                f.write("\n" + "=" * 80 + "\n")
            print(color_text(f"✓ Laporan berhasil diekspor ke file '{filename}'.", GREEN, bold=True))
        except IOError as e:
            print(color_text(f"⚠️  Gagal mengekspor laporan: {e}", RED, bold=True))
    else:
        print(color_text("⚠️  Pilihan tidak valid.", RED, bold=True))


def attendance_menu(classroom, attendance_records):
    """Menu utama absensi"""
    while True:
        print(color_text(f"\n=== Aplikasi Absensi - {classroom.getNamaKelas()} ===", BLUE, bold=True))
        print(f"{color_text('1', YELLOW, bold=True)}. Impor nama siswa dari file")
        print(f"{color_text('2', YELLOW, bold=True)}. Tambah siswa manual")
        print(f"{color_text('3', YELLOW, bold=True)}. Tampilkan siswa (Sorted)")
        print(f"{color_text('4', YELLOW, bold=True)}. Input absensi (Queue & Sequential)")
        print(f"{color_text('5', YELLOW, bold=True)}. Tampilkan absensi")
        print(f"{color_text('6', YELLOW, bold=True)}. Cari data absensi berdasarkan nama")
        print(f"{color_text('7', YELLOW, bold=True)}. Kelola nilai siswa")
        print(f"{color_text('8', YELLOW, bold=True)}. Cetak report kelas")
        print(f"{color_text('9', YELLOW, bold=True)}. Pindah ke kelas lain")
        print(f"{color_text('0', YELLOW, bold=True)}. Keluar aplikasi")

        pilihan = input(color_text("Pilih menu: ", YELLOW)).strip()

        if pilihan == "1":
            # Impor data siswa dari file teks atau JSON.
            source_file = input(color_text("Masukkan file daftar nama siswa: ", YELLOW)).strip()
            if not source_file:
                # Input kosong dihentikan supaya file sumber tidak ambigu.
                print(color_text("⚠️  File sumber tidak boleh kosong.", RED, bold=True))
                continue
            
            try:
                total = classroom.importStudentsFromFile(source_file)
                print(color_text(f"\n✓ {total} siswa berhasil diimpor, diurutkan, dan diberi nomor absen otomatis.\n", GREEN, bold=True))
            except FileNotFoundError as e:
                # File tidak ditemukan ditangani supaya program tidak crash.
                print(color_text(f"\n⚠️  {e}\n", RED, bold=True))

        elif pilihan == "2":
            # Tambah siswa manual, lalu simpan otomatis setelah diurutkan.
            nama = input(color_text("Nama siswa: ", YELLOW)).strip()
            if not nama:
                print(color_text("⚠️  Nama tidak boleh kosong.", RED, bold=True))
                continue

            classroom.addStudent(Student(nama))
            print(color_text("✓ Siswa berhasil ditambahkan dan tersimpan otomatis.", GREEN, bold=True))

        elif pilihan == "3":
            classroom.getStudents()

        elif pilihan == "4":
            # Input absensi berurutan dengan metode Queue dan Undo dengan Stack
            if classroom.students.is_empty():
                print(color_text("\n⚠️  Belum ada siswa di kelas ini.\n", RED, bold=True))
                continue

            tanggal = input(color_text("Masukkan tanggal absensi (contoh 2026-05-01): ", YELLOW)).strip()
            if not tanggal:
                print(color_text("\n⚠️  Tanggal tidak boleh kosong.\n", RED, bold=True))
                continue

            # Urutkan siswa berdasarkan nomor absen dan masukkan ke Queue
            sorted_students = classroom.sortStudentsByAbsen()
            attendance_queue = Queue()
            for s in sorted_students:
                attendance_queue.enqueue(s)

            undo_stack = Stack()

            print(color_text(f"\n--- Pengisian Absensi Berurutan untuk Kelas {classroom.getNamaKelas()} ---", BLUE, bold=True))
            print(color_text("Ketik 1/2/3/4 untuk mengisi, 'U' untuk Undo, 'C' untuk batal.", CYAN))

            while not attendance_queue.is_empty():
                current_student = attendance_queue.peek()
                print(f"\n[Absen: {current_student.getAbsen()}] {color_text(current_student.getNama(), CYAN, bold=True)}")
                print("Status Absensi:")
                print(f"{color_text('1', GREEN, bold=True)}. Hadir")
                print(f"{color_text('2', YELLOW, bold=True)}. Izin")
                print(f"{color_text('3', YELLOW, bold=True)}. Sakit")
                print(f"{color_text('4', RED, bold=True)}. Alpa")
                print(f"{color_text('U', BLUE, bold=True)}. Undo Aksi Sebelumnya")
                print(f"{color_text('C', RED, bold=True)}. Batal/Keluar")
                
                opsi = input(color_text("Pilih (1/2/3/4/U/C): ", YELLOW)).strip().upper()

                if opsi in ["1", "2", "3", "4"]:
                    status_map = {"1": "Hadir", "2": "Izin", "3": "Sakit", "4": "Alpa"}
                    status = status_map[opsi]
                    
                    # Dequeue siswa
                    student = attendance_queue.dequeue()
                    
                    # Hapus absensi siswa tersebut untuk tanggal ini jika sebelumnya sudah diisi
                    # agar tidak duplikat untuk tanggal yang sama
                    for record in list(attendance_records):
                        if record.getStudent().getNama().lower() == student.getNama().lower() and record.getDate() == tanggal:
                            attendance_records.remove(record)
                    
                    record = Attendance(student, tanggal, status)
                    attendance_records.append(record)
                    
                    # Push ke stack untuk Undo
                    undo_stack.push({
                        "type": "attendance",
                        "student": student,
                        "record": record
                    })
                    print(color_text(f"✓ Absen {student.getNama()} ({status}) disimpan.", GREEN, bold=True))

                elif opsi == "U":
                    if undo_stack.is_empty():
                        print(color_text("⚠️  Tidak ada absensi sebelumnya untuk di-Undo.", RED, bold=True))
                    else:
                        last_action = undo_stack.pop()
                        student_to_restore = last_action["student"]
                        record_to_remove = last_action["record"]
                        
                        # Hapus record dari database absensi berjalan
                        if record_to_remove in attendance_records:
                            attendance_records.remove(record_to_remove)
                            
                        # Kembalikan siswa ke depan antrean Queue
                        attendance_queue.enqueue_front(student_to_restore)
                        print(color_text(f"✓ Undo Berhasil: Absensi {student_to_restore.getNama()} dibatalkan dan kembali ke antrean.", GREEN, bold=True))

                elif opsi == "C":
                    print(color_text("⚠️  Pengisian absensi dihentikan.", RED, bold=True))
                    break
                else:
                    print(color_text("⚠️  Pilihan tidak valid.", RED, bold=True))

            # Setelah loop selesai/antrean habis, simpan otomatis ke file
            classroom.saveAttendanceToFile(attendance_records)
            print(color_text("\n✓ Semua pengisian absensi yang selesai telah disimpan ke file.\n", GREEN, bold=True))

        elif pilihan == "5":
            # Tampilkan seluruh absensi yang sudah dicatat selama sesi berjalan.
            if not attendance_records:
                print(color_text("\n⚠️  Belum ada data absensi.\n", YELLOW, bold=True))
            else:
                rows = []
                for i, record in enumerate(attendance_records, 1):
                    rows.append([
                        str(i),
                        record.getDate(),
                        str(record.getStudent().getAbsen()),
                        record.getStudent().getNama(),
                        record.getStatus()
                    ])
                print_table(["No", "Tanggal", "Absen", "Nama", "Status"], rows, f"DATA ABSENSI - {classroom.getNamaKelas()}")

        elif pilihan == "6":
            # Cari semua catatan absensi yang cocok dengan nama siswa.
            if not attendance_records:
                print(color_text("\n⚠️  Belum ada data absensi.\n", YELLOW, bold=True))
                continue
            
            nama_cari = input(color_text("Cari nama siswa: ", YELLOW)).strip()
            if not nama_cari:
                print(color_text("\n⚠️  Nama tidak boleh kosong.\n", RED, bold=True))
                continue
            
            results = search_attendance_by_name(attendance_records, nama_cari)
            
            if not results:
                print(color_text(f"\n⚠️  Tidak ada data absensi untuk '{nama_cari}'.\n", RED, bold=True))
            else:
                rows = []
                for i, record in enumerate(results, 1):
                    rows.append([
                        str(i),
                        record.getDate(),
                        str(record.getStudent().getAbsen()),
                        record.getStudent().getNama(),
                        record.getStatus()
                    ])
                print_table(["No", "Tanggal", "Absen", "Nama", "Status"], rows, f"DATA ABSENSI - {nama_cari}")

        elif pilihan == "7":
            # Kelola nilai siswa
            manage_grades_menu(classroom)

        elif pilihan == "8":
            # Cetak report kelas
            print_report_menu(classroom, attendance_records)

        elif pilihan == "9":
            # Saat pindah kelas, absensi yang sudah dicatat disimpan dulu ke file.
            classroom.saveAttendanceToFile(attendance_records)
            return None

        elif pilihan == "0":
            # Keluar aplikasi sambil memastikan absensi tersimpan ke JSON.
            classroom.saveAttendanceToFile(attendance_records)
            return False

        else:
            print(color_text("⚠️  Pilihan tidak valid.", RED, bold=True))
    
    return None


def main():
    # Fungsi utama yang menghubungkan menu kelas, data siswa, dan menu absensi.
    banner()  # Tampilkan banner ASCII art di awal program.
    ensure_app_data_dir()
    
    # Loop utama membuat aplikasi tetap aktif sampai user benar-benar memilih keluar.
    while True:
        nama_kelas = manage_classes_menu()
        
        # Jika kembali ke menu utama, keluar dari loop ini dan akhiri program.
        if nama_kelas is None:
            break
        
        # Saat kelas dipilih, data lama dimuat lagi dari file JSON.
        students = load_classroom_data(nama_kelas)
        classroom = ClassRoom(nama_kelas, students)
        
        attendance_records = load_attendance_data(nama_kelas)
        
        result = attendance_menu(classroom, attendance_records)
        
        # False berarti user memilih keluar aplikasi, bukan pindah kelas.
        if result is False:
            print(color_text("Terima kasih telah menggunakan Aplikasi Absensi!", GREEN, bold=True))
            break


if __name__ == "__main__" and "ipykernel" not in sys.modules:
    main()
