
import tkinter as tk
from tkinter import messagebox

# Class aplikasi konversi suhu
class KonversiSuhu:

    def __init__(self, root):
        self.root = root
        self.root.title("Konversi Suhu")
        self.root.geometry("350x250")

        # Label judul
        tk.Label(
            root,
            text="KONVERSI SUHU",
            font=("Arial", 16, "bold")
        ).pack(pady=15)

        # Label Celsius
        tk.Label(
            root,
            text="Masukkan Suhu Celsius:"
        ).pack()

        # Entry input
        self.entry_celsius = tk.Entry(
            root,
            width=25
        )
        self.entry_celsius.pack(pady=8)

        # Button konversi
        tk.Button(
            root,
            text="Konversi",
            command=self.konversi
        ).pack(pady=5)

        # Label hasil
        self.label_hasil = tk.Label(
            root,
            text="Hasil: -",
            font=("Arial", 12, "bold")
        )
        self.label_hasil.pack(pady=10)

    # Fungsi konversi suhu
    def konversi(self):
        try:
            celsius = float(
                self.entry_celsius.get()
            )

            fahrenheit = (celsius * 9/5) + 32

            self.label_hasil.config(
                text=f"Hasil: {fahrenheit:.2f} Fahrenheit"
            )

        except ValueError:
            messagebox.showerror(
                "Error",
                "Masukkan angka yang benar!"
            )


# Menjalankan aplikasi
root = tk.Tk()
app = KonversiSuhu(root)
root.mainloop()
