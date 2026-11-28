import tkinter as tk
from tkinter import messagebox

class KonverterSuhu:
    def __init__(self, root):
        self.root = root
        self.root.title("Konverter Suhu")
        self.root.geometry("300x200")

        tk.Label(root, text="Masukkan Suhu (Celsius):", font=("Arial", 11)).pack(pady=10)
        
        self.entry_celsius = tk.Entry(root, width=25, justify="center")
        self.entry_celsius.pack(pady=5)

        self.btn_konversi = tk.Button(root, text="Konversi ke Fahrenheit", command=self.hitung_konversi)
        self.btn_konversi.pack(pady=10)

        self.label_hasil = tk.Label(root, text="Hasil: - °F", font=("Arial", 12, "bold"))
        self.label_hasil.pack(pady=5)

    def hitung_konversi(self):
        input_user = self.entry_celsius.get().strip()
        # c. Validasi input numerik
        try:
            celsius = float(input_user)
            fahrenheit = (celsius * 9 / 5) + 32
            self.label_hasil.config(text=f"Hasil: {fahrenheit:.2f} °F")
        except ValueError:
            messagebox.showerror("Input Tidak Valid", "Harap masukkan angka yang valid (contoh: 36.5)!")
            self.entry_celsius.delete(0, tk.END)

if __name__ == "__main__":
    root = tk.Tk()
    app = KonverterSuhu(root)
    root.mainloop()