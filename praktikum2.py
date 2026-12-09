
# Class Pelanggan
class Pelanggan:
    def __init__(self, id_pelanggan, nama, email):
        self.id_pelanggan = id_pelanggan
        self.nama = nama
        self.email = email

    def tampilkan_info(self):
        print(f"ID    : {self.id_pelanggan}")
        print(f"Nama  : {self.nama}")
        print(f"Email : {self.email}")


# Dictionary pelanggan
daftar_pelanggan = {}


# Fungsi menambah pelanggan
def tambah_pelanggan(pelanggan):
    daftar_pelanggan[pelanggan.id_pelanggan] = pelanggan
    print("Pelanggan berhasil ditambahkan!")


# Fungsi menghapus pelanggan
def hapus_pelanggan(id_pelanggan):
    if id_pelanggan in daftar_pelanggan:
        del daftar_pelanggan[id_pelanggan]
        print("Pelanggan berhasil dihapus!")
    else:
        print("Pelanggan tidak ditemukan!")


# Fungsi mencari pelanggan
def cari_pelanggan(id_pelanggan):
    if id_pelanggan in daftar_pelanggan:
        daftar_pelanggan[id_pelanggan].tampilkan_info()
    else:
        print("Pelanggan tidak ditemukan!")


# Menambahkan data pelanggan
tambah_pelanggan(
    Pelanggan("P001", "Ainun", "ainun@gmail.com")
)
tambah_pelanggan(
    Pelanggan("P002", "Riski", "riski@gmail.com")
)
tambah_pelanggan(
    Pelanggan("P003", "Siti", "siti@gmail.com")
)


# Menampilkan seluruh pelanggan
print("\n=== DAFTAR PELANGGAN ===")
for pelanggan in daftar_pelanggan.values():
    pelanggan.tampilkan_info()
    print()

# Mencari pelanggan
print("=== PENCARIAN PELANGGAN ===")
cari_pelanggan("P002")

# Menghapus pelanggan
print("\n=== HAPUS PELANGGAN ===")
hapus_pelanggan("P003")

# Menampilkan data setelah penghapusan
print("\n=== DATA TERBARU ===")
for pelanggan in daftar_pelanggan.values():
    pelanggan.tampilkan_info()
    print()
