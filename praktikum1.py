
# Class Buku
class Buku:
    def __init__(self, judul, penulis, tahun):
        self.judul = judul
        self.penulis = penulis
        self.tahun = tahun

    def tampilkan_info(self):
        print(f"Judul   : {self.judul}")
        print(f"Penulis : {self.penulis}")
        print(f"Tahun   : {self.tahun}")


# Membuat list berisi 5 objek buku
daftar_buku = [
    Buku("Laskar Pelangi", "Andrea Hirata", 2005),
    Buku("Bumi", "Tere Liye", 2014),
    Buku("Negeri 5 Menara", "Ahmad Fuadi", 2009),
    Buku("Dilan 1990", "Pidi Baiq", 2014),
    Buku("Hujan", "Tere Liye", 2016)
]


# Fungsi mencari buku berdasarkan penulis
def cari_buku(nama_penulis):
    hasil = []

    for buku in daftar_buku:
        if buku.penulis.lower() == nama_penulis.lower():
            hasil.append(buku)

    return hasil


# Menampilkan hasil pencarian
print("=== DAFTAR BUKU ===")
for buku in daftar_buku:
    buku.tampilkan_info()
    print()

print("=== HASIL PENCARIAN ===")
hasil_pencarian = cari_buku("Tere Liye")

for buku in hasil_pencarian:
    buku.tampilkan_info()
    print()
