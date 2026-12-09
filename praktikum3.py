
import tkinter as tk
from tkinter import messagebox

# Membuat jendela utama
root = tk.Tk()
root.title("Aplikasi Input Data")
root.geometry("350x250")

# Membuat Label
label = tk.Label(
    root,
    text="Masukkan Nama Anda:",
    font=("Arial", 12)
)
label.pack(pady=10)

# Membuat Entry
entry = tk.Entry(root, width=30)
entry.pack(pady=5)


# Fungsi menampilkan isi Entry
def tampilkan():
    nama = entry.get()

    if nama.strip() == "":
        messagebox.showwarning(
            "Peringatan",
            "Nama tidak boleh kosong!"
        )
    else:
        messagebox.showinfo(
            "Informasi",
            "Halo, " + nama
        )


# Fungsi menghapus Entry
def hapus():
    entry.delete(0, tk.END)


# Membuat Button tampilkan
btn_tampil = tk.Button(
    root,
    text="Tampilkan",
    command=tampilkan
)
btn_tampil.pack(pady=5)

# Membuat Button hapus
btn_hapus = tk.Button(
    root,
    text="Hapus",
    command=hapus
)
btn_hapus.pack(pady=5)

# Menjalankan aplikasi
root.mainloop()
