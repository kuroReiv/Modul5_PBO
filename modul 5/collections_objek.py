class Buku:
    def __init__(self, judul, penulis, tahun):
        self.judul = judul
        self.penulis = penulis
        self.tahun = tahun

    def info(self):
        return f"'{self.judul}' oleh {self.penulis} ({self.tahun})"

# b. List berisi 5 objek buku
daftar_buku = [
    Buku("Laskar Pelangi", "Andrea Hirata", 2005),
    Buku("Bumi Manusia", "Pramoedya Ananta Toer", 1980),
    Buku("Sang Pemimpi", "Andrea Hirata", 2006),
    Buku("Filosofi Teras", "Henry Manampiring", 2018),
    Buku("Negeri 5 Menara", "Ahmad Fuadi", 2009)
]

# c. Fungsi mencari buku berdasarkan penulis
def cari_buku_penulis(daftar, nama_penulis):
    hasil = [b for b in daftar if nama_penulis.lower() in b.penulis.lower()]
    return hasil

# d. Tampilkan hasil pencarian
kata_kunci = "Andrea Hirata"
hasil_pencarian = cari_buku_penulis(daftar_buku, kata_kunci)

print(f"=== Hasil Pencarian Penulis: '{kata_kunci}' ===")
if hasil_pencarian:
    for buku in hasil_pencarian:
        print("-", buku.info())
else:
    print("Buku tidak ditemukan.")