class Pelanggan:
    def __init__(self, id_pelanggan, nama, email):
        self.id_pelanggan = id_pelanggan
        self.nama = nama
        self.email = email

    def info(self):
        return f"[{self.id_pelanggan}] {self.nama} - {self.email}"

# b. Dictionary menyimpan objek pelanggan
data_pelanggan = {
    "CUST01": Pelanggan("CUST01", "Rina Kartika", "rina@email.com"),
    "CUST02": Pelanggan("CUST02", "Doni Saputra", "doni@email.com")
}

# c. Fungsi tambah, hapus, cari, dan tampilkan
def tambah_pelanggan(db, pelanggan):
    if pelanggan.id_pelanggan in db:
        print(f"Gagal: ID {pelanggan.id_pelanggan} sudah terdaftar.")
    else:
        db[pelanggan.id_pelanggan] = pelanggan
        print(f"Berhasil menambah: {pelanggan.nama}")

def hapus_pelanggan(db, id_pelanggan):
    if id_pelanggan in db:
        terhapus = db.pop(id_pelanggan)
        print(f"Berhasil menghapus: {terhapus.nama}")
    else:
        print(f"Gagal: ID {id_pelanggan} tidak ditemukan.")

def cari_pelanggan(db, id_pelanggan):
    pelanggan = db.get(id_pelanggan)
    if pelanggan:
        print(f"Ditemukan -> {pelanggan.info()}")
    else:
        print(f"Pelanggan dengan ID {id_pelanggan} tidak ditemukan.")

def tampilkan_semua(db):
    print("\n=== Daftar Seluruh Pelanggan ===")
    for p in db.values():
        print(p.info())

# Eksekusi program
tambah_pelanggan(data_pelanggan, Pelanggan("CUST03", "Siti Aminah", "siti@email.com"))
cari_pelanggan(data_pelanggan, "CUST02")
hapus_pelanggan(data_pelanggan, "CUST01")
tampilkan_semua(data_pelanggan)