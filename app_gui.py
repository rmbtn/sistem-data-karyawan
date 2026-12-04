import tkinter as tk
from tkinter import ttk, messagebox
from datetime import datetime
import mysql.connector

DB = dict(host="localhost", user="root", password="", database="db_karyawan")


def jalankan(sql, params=(), ambil=False):
    db = mysql.connector.connect(**DB)
    try:
        cur = db.cursor()
        cur.execute(sql, params)
        hasil = cur.fetchall() if ambil else None
        db.commit()
        return hasil
    finally:
        db.close()


def aman(fungsi):
    def bungkus(*a):
        try:
            fungsi(*a)
        except mysql.connector.IntegrityError:
            messagebox.showerror("Gagal", "NIP sudah terdaftar.")
        except mysql.connector.Error as e:
            messagebox.showerror("Error database", f"{e}\n\nPastikan MySQL di XAMPP menyala.")
    return bungkus


def baca_form():
    d = [e.get().strip() for e in entri]
    if not all(d):
        messagebox.showwarning("Peringatan", "Semua kolom harus diisi.")
        return None
    if not d[4].isdigit():
        messagebox.showwarning("Peringatan", "Gaji harus berupa angka.")
        return None
    try:
        datetime.strptime(d[5], "%Y-%m-%d")
    except ValueError:
        messagebox.showwarning("Peringatan", "Format tanggal harus YYYY-MM-DD.")
        return None
    return d


def bersihkan():
    for e in entri:
        e.delete(0, "end")
    tabel.selection_remove(*tabel.selection())


def id_terpilih():
    pilih = tabel.selection()
    if not pilih:
        messagebox.showwarning("Peringatan", "Klik dulu data di tabel.")
    return pilih[0] if pilih else None


@aman
def tampil(*_):
    baris = jalankan("SELECT * FROM karyawan WHERE nama LIKE %s ORDER BY id",
                     (f"%{cari.get().strip()}%",), ambil=True)
    tabel.delete(*tabel.get_children())
    for r in baris:
        tabel.insert("", "end", iid=r[0], values=(r[0], r[1], r[2], r[3], r[4], int(r[5]), r[6]))
    total = sum(int(r[5]) for r in baris)
    info.config(text=f"Jumlah karyawan: {len(baris)}   |   Total gaji: Rp {total:,}".replace(",", "."))


@aman
def tambah():
    d = baca_form()
    if d:
        jalankan("INSERT INTO karyawan (nip, nama, jabatan, departemen, gaji, tanggal_masuk) "
                 "VALUES (%s, %s, %s, %s, %s, %s)", d)
        bersihkan()
        tampil()


@aman
def ubah():
    id_k = id_terpilih()
    d = baca_form() if id_k else None
    if d:
        jalankan("UPDATE karyawan SET nip=%s, nama=%s, jabatan=%s, departemen=%s, gaji=%s, "
                 "tanggal_masuk=%s WHERE id=%s", d + [id_k])
        bersihkan()
        tampil()


@aman
def hapus():
    id_k = id_terpilih()
    if id_k and messagebox.askyesno("Konfirmasi", "Yakin hapus data ini?"):
        jalankan("DELETE FROM karyawan WHERE id=%s", (id_k,))
        bersihkan()
        tampil()


def pilih_baris(_=None):
    pilih = tabel.selection()
    if pilih:
        nilai = tabel.item(pilih[0])["values"][1:]
        for e, v in zip(entri, nilai):
            e.delete(0, "end")
            e.insert(0, v)


# ---------------- TAMPILAN ----------------
root = tk.Tk()
root.title("Sistem Data Karyawan")
root.geometry("1000x600")

tk.Label(root, text="SISTEM DATA KARYAWAN", font=("Segoe UI", 16, "bold"),
         bg="#1f4e79", fg="white", pady=12).pack(fill="x")

form = tk.LabelFrame(root, text="Input Data Karyawan")
form.pack(fill="x", padx=15, pady=10)
form.columnconfigure(1, weight=1)
form.columnconfigure(3, weight=1)
entri = []
for i, teks in enumerate(["NIP", "Nama", "Jabatan", "Departemen", "Gaji", "Tanggal (YYYY-MM-DD)"]):
    baris, kolom = i % 3, (i // 3) * 2
    tk.Label(form, text=teks).grid(row=baris, column=kolom, sticky="w", padx=10, pady=5)
    e = tk.Entry(form)
    e.grid(row=baris, column=kolom + 1, sticky="ew", padx=10, pady=5)
    entri.append(e)

bar = tk.Frame(root)
bar.pack(fill="x", padx=15)
for teks, warna, aksi in [("Tambah", "#ff0000", tambah), ("Ubah", "#2f7de1", ubah),
                          ("Hapus", "#d9534f", hapus), ("Bersihkan", "#e08c1a", bersihkan)]:
    tk.Button(bar, text=teks, bg=warna, fg="white", width=12, command=aksi).pack(side="left", padx=(0, 8))
cari = tk.Entry(bar, width=25)
cari.pack(side="right")
tk.Label(bar, text="Cari nama:").pack(side="right", padx=5)
cari.bind("<KeyRelease>", tampil)

kolom = ("ID", "NIP", "Nama", "Jabatan", "Departemen", "Gaji", "Tanggal Masuk")
isi = tk.Frame(root)
isi.pack(fill="both", expand=True, padx=15, pady=10)
tabel = ttk.Treeview(isi, columns=kolom, show="headings")
scroll = ttk.Scrollbar(isi, orient="vertical", command=tabel.yview)
tabel.configure(yscrollcommand=scroll.set)
for k in kolom:
    tabel.heading(k, text=k)
    tabel.column(k, width=60 if k == "ID" else 130)
scroll.pack(side="right", fill="y")
tabel.pack(side="left", fill="both", expand=True)
tabel.bind("<<TreeviewSelect>>", pilih_baris)

info = tk.Label(root, bg="#1f4e79", fg="white", anchor="w", padx=15, pady=6)
info.pack(fill="x")

tampil()
root.mainloop()
