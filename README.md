# Sistem Data Karyawan (CRUD Python + MySQL)

Aplikasi sederhana dengan tampilan jendela (GUI Tkinter) untuk mengelola data karyawan.

- Nama : Noel Rambitan
- NIM  : 25210104

## Link
- Repositori GitHub : [https://github.com/rmbtn/sistem-data-karyawan]
- Google Drive (mentahan aplikasi) : [https://drive.google.com/drive/folders/1Ra5yo6Txxh1oF68mJDts5JQiwrt3pHVx?usp=sharing]

## Fitur (CRUD)
| Tombol | Fungsi | Perintah SQL |
|--------|--------|--------------|
| Tambah | Menambah karyawan (Create) | INSERT |
| Tabel + Cari nama | Menampilkan dan mencari data (Read) | SELECT |
| Ubah | Mengubah data yang dipilih (Update) | UPDATE |
| Hapus | Menghapus data yang dipilih (Delete) | DELETE |

## Teknologi
- Python 3 dan Tkinter (GUI)
- MySQL (XAMPP + phpMyAdmin)
- Library: mysql-connector-python

## Cara Menjalankan
1. Nyalakan **MySQL** di XAMPP Control Panel.
2. Buka phpMyAdmin (`localhost/phpmyadmin`), klik **Impor**, pilih `db_karyawan.sql`, lalu **Kirim**.
3. Install library:
   ```
   pip install mysql-connector-python
   ```
4. Jalankan aplikasi:
   ```
   python app_gui.py
   ```

## Struktur Tabel `karyawan`
| Kolom | Tipe | Keterangan |
|-------|------|------------|
| id | INT | Primary key, auto increment |
| nip | VARCHAR(20) | Unik |
| nama | VARCHAR(100) | Nama karyawan |
| jabatan | VARCHAR(50) | Jabatan |
| departemen | VARCHAR(50) | Departemen |
| gaji | DECIMAL(12,2) | Gaji |
| tanggal_masuk | DATE | Format YYYY-MM-DD |
