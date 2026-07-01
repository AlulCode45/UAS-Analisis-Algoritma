# Dokumentasi Lengkap Alur Kerja & Fungsionalitas Aplikasi Absensi & Nilai Siswa

Dokumen ini berisi dokumentasi detail alur kerja (workflow) per menu, flowchart dengan simbol terstandar, penjelasan algoritma, serta contoh Input/Output (I/O) riil pada terminal untuk mempermudah penyusunan laporan akademis Anda.

---

## 📌 1. Legenda Simbol Flowchart (Standar ISO)

Untuk keperluan laporan ilmiah, simbol yang digunakan dalam flowchart Mermaid di bawah ini mengikuti kaidah standar:
*   `([Mulai / Selesai])` : **Terminator** (Oval/Kapsul) - Menandai awal dan akhir alur.
*   `[Proses]` : **Process** (Persegi Panjang) - Operasi internal, kalkulasi, pemrosesan data di memori.
*   `[/Input / Output/]` : **Data I/O** (Jajar Genjang) - Masukan dari keyboard, keluaran ke terminal, atau operasi baca/tulis file berkas.
*   `{Keputusan}` : **Decision** (Belah Ketupat) - Pengujian kondisi logis/pilihan menu.
*   `{{Persiapan}}` : **Preparation** (Segi Enam) - Inisialisasi variabel, pembuatan struktur data kosong.

---

## 📂 2. Diagram Alur Utama (Main Flowchart)

Menggambarkan siklus hidup program sejak dijalankan, memproses folder penyimpanan kelas, hingga memuat sub-menu.

```mermaid
flowchart TD
Start([Mulai Aplikasi]) --> CheckDir[/Periksa Folder app-data & classes.json/]
CheckDir --> MenuKelas{Menu Kelola Kelas}

MenuKelas -- Opsi 0 --> ExitProgram[/Tampilkan Pesan Keluar/]
ExitProgram --> End([Selesai])

MenuKelas -- Opsi Pilih Kelas --> LoadData[/Baca file JSON Siswa & Absensi kelas/]
LoadData --> InitLL[Inisialisasi data siswa ke StudentLinkedList]
InitLL --> MenuUtama{Pilih Opsi Menu 1-9 & 0}

MenuKelas -- Opsi Buat Kelas --> InputClassName[/Input Nama Kelas Baru/]
InputClassName --> CreateClassFile[/Buat File JSON & Update classes.json/]
CreateClassFile --> MenuKelas

MenuUtama -- Opsi 1-8 --> ProcessSub[Proses Menu Fungsionalitas]
ProcessSub --> MenuUtama

MenuUtama -- Opsi 9 --> SaveState[/Simpan Absensi ke JSON Kelas/]
SaveState --> MenuKelas

MenuUtama -- Opsi 0 --> SaveAll[/Simpan Absensi ke JSON Kelas/]
SaveAll --> ExitProgram
```

---

## 📊 3. Alur Detil & Contoh I/O per Opsi Menu

---

### Opsi 1: Impor Nama Siswa dari File
Membaca daftar nama dari file teks (`.txt`) atau berkas JSON, menyaring nama unik, serta menyimpannya secara urut alfabetis.

#### A. Flowchart Opsi 1
```mermaid
flowchart TD
Start1([Mulai Menu 1]) --> InputPath[/Input Nama File Sumber/]
InputPath --> CheckFile{Apakah File Ada?}
CheckFile -- Tidak --> ErrorFile[/Tampilkan Error: File Tidak Ditemukan/]
ErrorFile --> End1([Kembali ke Menu Utama])

CheckFile -- Ya --> ReadFile[/Baca Nama Siswa dari File/]
ReadFile --> FilterUnique[Saring Nama Duplikat menggunakan Set]
FilterUnique --> QuickSort[Urutkan Nama dengan Quick Sort]
QuickSort --> BuildLL[Masukkan ke StudentLinkedList]
BuildLL --> WriteJSON[/Simpan data ke file .json kelas/]
WriteJSON --> ShowSuccess[/Tampilkan Pesan Sukses Impor/]
ShowSuccess --> End1
```

#### B. Contoh Input / Output (Terminal)
*   **Input**:
```text
Pilih menu: 1
Masukkan file daftar nama siswa: siswa.txt
```
*   **Output**:
```text
✓ 3 siswa berhasil diimpor, diurutkan, dan diberi nomor absen otomatis.
```

---

### Opsi 2: Tambah Siswa Manual
Menambahkan satu orang siswa baru secara dinamis ke dalam Linked List, mengurutkan ulang (Quick Sort), lalu memberikan nomor absen secara otomatis.

#### A. Flowchart Opsi 2
```mermaid
flowchart TD
Start2([Mulai Menu 2]) --> InputName[/Input Nama Siswa Baru/]
InputName --> CheckEmpty{Nama Kosong?}
CheckEmpty -- Ya --> ErrorEmpty[/Tampilkan Error: Nama tidak boleh kosong/]
ErrorEmpty --> End2([Kembali ke Menu Utama])

CheckEmpty -- Tidak --> AppendLL[Tambahkan Node Siswa ke StudentLinkedList]
AppendLL --> ConvertToList[Konversi Linked List ke Python List]
ConvertToList --> SortList[Urutkan dengan Quick Sort secara Case-Insensitive]
SortList --> UpdateAbsen[Perbarui absen = Indeks + 1]
UpdateAbsen --> RebuildLL[Konversi kembali ke StudentLinkedList]
RebuildLL --> WriteJSON[/Tulis data terbaru ke file .json kelas/]
WriteJSON --> ShowSuccess[/Tampilkan Pesan Sukses Tambah Siswa/]
ShowSuccess --> End2
```

#### B. Contoh Input / Output (Terminal)
*   **Input**:
```text
Pilih menu: 2
Nama siswa: Budi Santoso
```
*   **Output**:
```text
✓ Siswa berhasil ditambahkan dan tersimpan otomatis.
```

---

### Opsi 3: Tampilkan Siswa (Sorted)
Mengambil data siswa dari Linked List, mengurutkannya berdasarkan nama alfabetis menggunakan Quick Sort, lalu menampilkannya dalam tabel berwarna.

#### A. Flowchart Opsi 3
```mermaid
flowchart TD
Start3([Mulai Menu 3]) --> CheckEmpty{Apakah Linked List Kosong?}
CheckEmpty -- Ya --> ErrorEmpty[/Tampilkan Warning: Belum ada siswa/]
ErrorEmpty --> End3([Kembali ke Menu Utama])

CheckEmpty -- Tidak --> ConvertList[Konversi Linked List ke Python List]
ConvertList --> QuickSort[Jalankan Quick Sort berdasarkan Nama]
QuickSort --> CompileRows[Susun data No, No Absen, Nama Siswa]
CompileRows --> PrintTable[/Cetak tabel data siswa di layar terminal/]
PrintTable --> End3
```

#### B. Contoh Input / Output (Terminal)
*   **Output**:
```text
Pilih menu: 3

================================================================================
                            DATA SISWA - Kelas 10 A                             
================================================================================
No | Nomor Absen | Nama Siswa
-------------------------------------
1  | 1           | Ahmad Fauzi
2  | 2           | Budi Santoso
3  | 3           | Citra Lestari
================================================================================
```

---

### Opsi 4: Input Absensi (Queue & Sequential)
Proses absensi seluruh siswa satu per satu dimulai dari absen 1 hingga habis menggunakan **Queue**, lengkap dengan fitur Undo menggunakan **Stack**.

#### A. Flowchart Opsi 4
```mermaid
flowchart TD
Start4([Mulai Menu 4]) --> CheckEmpty{Linked List Kosong?}
CheckEmpty -- Ya --> ErrorEmpty[/Tampilkan Error: Belum ada siswa/]
ErrorEmpty --> End4([Kembali ke Menu Utama])

CheckEmpty -- Tidak --> InputDate[/Input Tanggal Absensi/]
InputDate --> SortAbsen[Urutkan Siswa berdasarkan Nomor Absen]
SortAbsen --> EnqueueQueue[Masukkan semua siswa ke Queue]
EnqueueQueue --> InitStack{{Inisialisasi Undo Stack kosong}}

InitStack --> LoopQueue{Queue Kosong?}
LoopQueue -- Ya --> SaveJSON[/Simpan absensi berjalan ke JSON kelas/]
SaveJSON --> ShowDone[/Tampilkan: Semua absensi disimpan/]
ShowDone --> End4

LoopQueue -- Tidak --> PeekQueue[Ambil Siswa terdepan dari Queue]
PeekQueue --> DisplayStudent[/Tampilkan info Siswa & Pilihan Status Kehadiran/]
DisplayStudent --> InputOption[/Input Opsi Kehadiran 1-4 / U / C/]

InputOption -->|Opsi 1-4 Hadir/Izin/Sakit/Alpa| DequeueQueue[Dequeue Siswa dari Queue]
DequeueQueue --> AddRecord[Catat absensi ke daftar berjalan]
AddRecord --> PushStack[Push aksi ke Undo Stack]
PushStack --> LoopQueue

InputOption -->|Opsi U Undo| CheckStack{Apakah Undo Stack Kosong?}
CheckStack -- Ya --> ShowWarnStack[/Tampilkan: Tidak ada absensi untuk di-undo/]
ShowWarnStack --> LoopQueue
CheckStack -- Tidak --> PopStack[Pop aksi terakhir dari Undo Stack]
PopStack --> RemoveRecord[Hapus catatan absensi dari daftar berjalan]
RemoveRecord --> PrependQueue[Kembalikan Siswa ke Depan Queue]
PrependQueue --> LoopQueue

InputOption -->|Opsi C Batal| SaveJSON
```

#### B. Contoh Input / Output (Terminal)
*   **Input & Interaksi**:
```text
Pilih menu: 4
Masukkan tanggal absensi (contoh 2026-05-01): 2026-07-01

--- Pengisian Absensi Berurutan untuk Kelas Kelas 10 A ---
Ketik 1/2/3/4 untuk mengisi, 'U' untuk Undo, 'C' untuk batal.

[Absen: 1] Ahmad Fauzi
Status Absensi:
1. Hadir
2. Izin
3. Sakit
4. Alpa
U. Undo Aksi Sebelumnya
C. Batal/Keluar
Pilih (1/2/3/4/U/C): 1
✓ Absen Ahmad Fauzi (Hadir) disimpan.

[Absen: 2] Budi Santoso
Status Absensi:
...
Pilih (1/2/3/4/U/C): U
✓ Undo Berhasil: Absensi Ahmad Fauzi dibatalkan dan kembali ke antrean.
```

---

### Opsi 5: Tampilkan Absensi
Menampilkan seluruh daftar riwayat absensi yang tersimpan selama sesi atau kelas berjalan.

#### A. Flowchart Opsi 5
```mermaid
flowchart TD
Start5([Mulai Menu 5]) --> CheckEmpty{Apakah daftar absensi kosong?}
CheckEmpty -- Ya --> ShowWarn[/Tampilkan Warning: Belum ada data absensi/]
ShowWarn --> End5([Kembali ke Menu Utama])

CheckEmpty -- Tidak --> CompileRows[Susun data: No, Tanggal, Absen, Nama, Status]
CompileRows --> PrintTable[/Cetak tabel absensi di terminal dengan pewarnaan status/]
PrintTable --> End5
```

#### B. Contoh Input / Output (Terminal)
*   **Output**:
```text
Pilih menu: 5

================================================================================
                           DATA ABSENSI - Kelas 10 A                            
================================================================================
No | Tanggal    | Absen | Nama         | Status
-------------------------------------------------
1  | 2026-07-01 | 1     | Ahmad Fauzi  | Hadir
2  | 2026-07-01 | 2     | Budi Santoso | Sakit
================================================================================
```

---

### Opsi 6: Cari Data Absensi berdasarkan Nama
Melakukan pencarian linier pada data absensi berjalan untuk menemukan catatan absensi siswa tertentu.

#### A. Flowchart Opsi 6
```mermaid
flowchart TD
Start6([Mulai Menu 6]) --> CheckEmpty{Apakah records kosong?}
CheckEmpty -- Ya --> ShowWarn[/Tampilkan Warning: Belum ada data absensi/]
ShowWarn --> End6([Kembali ke Menu Utama])

CheckEmpty -- Tidak --> InputSearch[/Input Nama Siswa yang Dicari/]
InputSearch --> LinearSearch[Cari catatan dengan mencocokkan Nama secara Case-Insensitive]
LinearSearch --> CheckResults{Apakah Hasil Pencarian Ditemukan?}

CheckResults -- Tidak --> ShowNotFound[/Tampilkan: Data absensi tidak ditemukan/]
ShowNotFound --> End6

CheckResults -- Ya --> PrintTable[/Cetak tabel pencarian absensi khusus siswa tersebut/]
PrintTable --> End6
```

#### B. Contoh Input / Output (Terminal)
*   **Input**:
```text
Pilih menu: 6
Cari nama siswa: budi
```
*   **Output**:
```text
================================================================================
                           DATA ABSENSI - Budi Santoso                              
================================================================================
No | Tanggal    | Absen | Nama         | Status
-------------------------------------------------
1  | 2026-07-01 | 2     | Budi Santoso | Sakit
================================================================================
```

---

### Opsi 7: Kelola Nilai Siswa
Menggunakan **Binary Search** untuk mencari siswa, menginput nilai ke dalam dictionary, serta merekam riwayat aksi di **Stack** untuk mendukung Undo.

#### A. Flowchart Opsi 7
```mermaid
flowchart TD
Start7([Mulai Menu 7]) --> CheckEmpty{Apakah Kelas Kosong?}
CheckEmpty -- Ya --> ShowWarn[/Tampilkan: Belum ada siswa/]
ShowWarn --> End7([Kembali ke Menu Absensi])

CheckEmpty -- Tidak --> PrintList[/Cetak daftar nama siswa kelas/]
PrintList --> GradeMenu{Pilih Menu Kelola Nilai}

GradeMenu -->|Opsi 0 Kembali| End7

GradeMenu -->|Opsi 1 Tambah/Ubah| ChooseSearch[/Pilih Metode Cari: Nama atau Absen/]
ChooseSearch --> BinarySearch[Jalankan Binary Search untuk mencari Siswa]
BinarySearch --> CheckFound{Siswa Ditemukan?}
CheckFound -- Tidak --> ErrorSearch[/Tampilkan: Siswa tidak ditemukan/]
ErrorSearch --> GradeMenu
CheckFound -- Ya --> InputGrade[/Input Komponen Nilai & Skor 0-100/]
InputGrade --> SaveGrade[Simpan ke dictionary Student & Update file JSON]
SaveGrade --> PushUndoAdd[Push aksi grade_add & old_score ke Undo Stack]
PushUndoAdd --> GradeMenu

GradeMenu -->|Opsi 2 Hapus| ChooseSearchDel[/Pilih Metode Cari: Nama atau Absen/]
ChooseSearchDel --> BinarySearchDel[Jalankan Binary Search]
BinarySearchDel --> CheckFoundDel{Siswa Ditemukan?}
CheckFoundDel -- Tidak --> ErrorSearch
CheckFoundDel -- Ya --> InputSubject[/Input Komponen Nilai yang Dihapus/]
InputSubject --> RemoveGrade[Hapus komponen dari Student & Update file JSON]
RemoveGrade --> PushUndoDel[Push aksi grade_delete & old_score ke Undo Stack]
PushUndoDel --> GradeMenu

GradeMenu -->|Opsi U Undo| CheckStack{Apakah Undo Stack Kosong?}
CheckStack -- Ya --> ShowWarnStack[/Tampilkan: Tidak ada aksi nilai untuk di-undo/]
ShowWarnStack --> GradeMenu
CheckStack -- Tidak --> PopStack[Pop aksi terakhir dari Undo Stack]
PopStack --> RevertAction[Kembalikan nilai/skor siswa ke data sebelumnya]
RevertAction --> UpdateJSON[/Tulis data pemulihan ke file JSON kelas/]
UpdateJSON --> GradeMenu
```

#### B. Contoh Input / Output (Terminal)
*   **Input & Interaksi**:
```text
Pilih menu: 7

=== Kelola Nilai Siswa - Kelas 10 A ===
... (Tabel Siswa) ...
Pilihan Menu:
1. Tambah/Ubah Nilai Siswa
2. Hapus Nilai Siswa
U. Undo Aksi Terakhir
0. Kembali ke Menu Absensi
Pilih menu: 1

Cari siswa penerima nilai:
1. Berdasarkan Nama
2. Berdasarkan Nomor Absen
Pilih (1/2): 2
Nomor absen siswa: 1

Siswa terpilih: Ahmad Fauzi (Absen: 1)
Nilai saat ini: {}
Masukkan nama komponen nilai (contoh: UTS, UAS, Tugas 1): UTS
Masukkan nilai untuk 'UTS' (0-100): 90
✓ Nilai 'UTS' untuk Ahmad Fauzi berhasil disimpan/diperbarui.
```

---

### Opsi 8: Cetak Report Kelas
Melakukan perhitungan persentase kehadiran dan rata-rata akademik, lalu menampilkannya ke terminal atau mengekspornya ke berkas teks.

#### A. Flowchart Opsi 8
```mermaid
flowchart TD
Start8([Mulai Menu 8]) --> CheckEmpty{Apakah Kelas Kosong?}
CheckEmpty -- Ya --> ShowWarn[/Tampilkan: Belum ada siswa/]
ShowWarn --> End8([Kembali ke Menu Utama])

CheckEmpty -- Tidak --> GetStudents[Ambil semua siswa berdasarkan Absen]
GetStudents --> LoopCalc[Hitung rata-rata Nilai & Kehadiran tiap siswa]
LoopCalc --> CompileReport[Susun data No Absen, Nama, Kehadiran, Nilai Rerata, Detail]
CompileReport --> ChooseFormat{Pilih Opsi Format Cetak}

ChooseFormat -->|Opsi 1 Terminal| PrintScreen[/Cetak tabel ringkasan report berwarna di terminal/]
PrintScreen --> End8

ChooseFormat -->|Opsi 2 Ekspor File| ExportFile[/Tulis laporan berformat ke berkas txt kelas/]
ExportFile --> ShowSuccess[/Tampilkan: Laporan sukses diekspor ke file/]
ShowSuccess --> End8
```

#### B. Contoh Input / Output (Terminal)
*   **Input**:
```text
Pilih menu: 8

Format Cetak Report:
1. Tampilkan di Terminal
2. Ekspor ke File Teks
Pilih (1/2): 1
```
*   **Output**:
```text
================================================================================
                     LAPORAN PERKEMBANGAN KELAS - Kelas 10 A                         
================================================================================
No. Absen | Nama Siswa    | Kehadiran (Presentase) | Rata-rata Nilai | Detail Nilai
--------------------------------------------------------------------------------
1         | Ahmad Fauzi   | 1/1 (100.0%)           | 90.00           | UTS: 90.0
2         | Budi Santoso  | 0/1 (0.0%)             | -               | -
================================================================================
```

---

### Opsi 9: Pindah ke Kelas Lain
Menyimpan data absensi berjalan ke dalam file JSON kelas terkait, lalu keluar ke menu pemilihan kelas utama.

#### A. Flowchart Opsi 9
```mermaid
flowchart TD
Start9([Mulai Menu 9]) --> SaveState[/Simpan records absensi ke JSON berkas kelas/]
SaveState --> End9([Kembali ke Menu Pemilihan Kelas])
```

#### B. Contoh Input / Output (Terminal)
*   **Input**:
```text
Pilih menu: 9
```
*   **Output**:
```text
=== Kelola Kelas ===
... (Kembali ke Daftar Kelas) ...
```

---

### Opsi 0: Keluar Aplikasi
Menyimpan seluruh perubahan absensi, mencetak pesan penutupan program, lalu mematikan program secara aman.

#### A. Flowchart Opsi 0
```mermaid
flowchart TD
Start0([Mulai Menu 0]) --> SaveState[/Simpan records absensi ke JSON berkas kelas/]
SaveState --> ShowExit[/Tampilkan: Terima kasih telah menggunakan Aplikasi Absensi!/]
ShowExit --> Terminate([Keluar Program])
```

#### B. Contoh Input / Output (Terminal)
*   **Input**:
```text
Pilih menu: 0
```
*   **Output**:
```text
Terima kasih telah menggunakan Aplikasi Absensi!
```
