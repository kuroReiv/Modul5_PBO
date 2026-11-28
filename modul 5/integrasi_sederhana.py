import tkinter as tk
from tkinter import messagebox, simpledialog, ttk

class Tugas:
    def __init__(self, deskripsi, status="Belum Selesai"):
        self.deskripsi = deskripsi
        self.status = status

class AplikasiTodoList:
    def __init__(self, root):
        self.root = root
        self.root.title("Manajemen Tugas (To-Do List)")
        self.root.geometry("500x380")

        # b. List of objects
        self.daftar_tugas = []

        # Input Frame
        frame_input = tk.Frame(root, pady=10)
        frame_input.pack()

        tk.Label(frame_input, text="Tugas Baru:").pack(side=tk.LEFT, padx=5)
        self.entry_tugas = tk.Entry(frame_input, width=35)
        self.entry_tugas.pack(side=tk.LEFT, padx=5)
        tk.Button(frame_input, text="Tambah", command=self.tambah_tugas).pack(side=tk.LEFT)

        # c. Frame Tombol Aksi
        frame_aksi = tk.Frame(root, pady=5)
        frame_aksi.pack()

        tk.Button(frame_aksi, text="Tandai Selesai", command=self.tandai_selesai).pack(side=tk.LEFT, padx=5)
        tk.Button(frame_aksi, text="Edit Tugas", command=self.edit_tugas).pack(side=tk.LEFT, padx=5)
        tk.Button(frame_aksi, text="Hapus Tugas", command=self.hapus_tugas).pack(side=tk.LEFT, padx=5)

        # d. Treeview untuk menampilkan tugas
        self.tree = ttk.Treeview(root, columns=("Deskripsi", "Status"), show="headings")
        self.tree.heading("Deskripsi", text="Deskripsi Tugas")
        self.tree.heading("Status", text="Status")
        self.tree.column("Deskripsi", width=320)
        self.tree.column("Status", width=120, anchor="center")
        self.tree.pack(fill=tk.BOTH, expand=True, padx=10, pady=10)

    def refresh_tabel(self):
        for item in self.tree.get_children():
            self.tree.delete(item)
        for idx, tugas in enumerate(self.daftar_tugas):
            self.tree.insert("", tk.END, iid=str(idx), values=(tugas.deskripsi, tugas.status))

    def tambah_tugas(self):
        deskripsi = self.entry_tugas.get().strip()
        if deskripsi:
            self.daftar_tugas.append(Tugas(deskripsi))
            self.entry_tugas.delete(0, tk.END)
            self.refresh_tabel()
        else:
            messagebox.showwarning("Peringatan", "Deskripsi tugas tidak boleh kosong!")

    def get_selected_index(self):
        selected = self.tree.selection()
        if not selected:
            messagebox.showwarning("Peringatan", "Pilih tugas pada tabel terlebih dahulu!")
            return None
        return int(selected[0])

    def tandai_selesai(self):
        idx = self.get_selected_index()
        if idx is not None:
            self.daftar_tugas[idx].status = "Selesai ✔"
            self.refresh_tabel()

    def edit_tugas(self):
        idx = self.get_selected_index()
        if idx is not None:
            tugas_lama = self.daftar_tugas[idx].deskripsi
            tugas_baru = simpledialog.askstring("Edit Tugas", "Ubah deskripsi tugas:", initialvalue=tugas_lama)
            if tugas_baru and tugas_baru.strip():
                self.daftar_tugas[idx].deskripsi = tugas_baru.strip()
                self.refresh_tabel()

    def hapus_tugas(self):
        idx = self.get_selected_index()
        if idx is not None:
            del self.daftar_tugas[idx]
            self.refresh_tabel()

if __name__ == "__main__":
    root = tk.Tk()
    app = AplikasiTodoList(root)
    root.mainloop()