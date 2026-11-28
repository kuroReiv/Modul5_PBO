import tkinter as tk
from tkinter import messagebox

class AplikasiSederhana:
    def __init__(self, root):
        self.root = root
        self.root.title("Latihan GUI Dasar")
        self.root.geometry("320x200")

        # a. Komponen Label, Entry, dan Button
        self.label = tk.Label(root, text="Masukkan Pesan Anda:", font=("Arial", 11))
        self.label.pack(pady=10)

        self.entry = tk.Entry(root, width=35)
        self.entry.pack(pady=5)

        self.btn_tampil = tk.Button(root, text="Tampilkan Pesan", command=self.tampilkan_pesan)
        self.btn_tampil.pack(pady=5)

        # c. Button menghapus isi Entry
        self.btn_hapus = tk.Button(root, text="Hapus Teks", command=self.hapus_teks)
        self.btn_hapus.pack(pady=5)

    # b. Menampilkan isi Entry di messagebox
    def tampilkan_pesan(self):
        teks = self.entry.get().strip()
        if teks:
            messagebox.showinfo("Isi Pesan", f"Anda mengetik:\n{teks}")
        else:
            messagebox.showwarning("Peringatan", "Kolom input masih kosong!")

    def hapus_teks(self):
        self.entry.delete(0, tk.END)

if __name__ == "__main__":
    root = tk.Tk()
    app = AplikasiSederhana(root)
    root.mainloop()