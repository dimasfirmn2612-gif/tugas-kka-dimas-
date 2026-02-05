class Produk:
    def __init__(self, kategori, nama, spesifikasi, harga, pajak):
        self.kategori = kategori
        self.nama = nama
        self.spesifikasi = spesifikasi
        self.harga = harga
        self.pajak = pajak
        self.stok = 0

    def tambah_stok(self, jumlah):
        if jumlah < 0:
            print(f"Gagal update stok {self.nama}! Stok tidak boleh negatif ({jumlah}).")
        else:
            self.stok += jumlah
            print(f"Berhasil menambahkan stok {self.nama}: {jumlah} unit.")

    def hitung_subtotal(self, jumlah_beli):
        harga_pajak = self.harga * self.pajak
        return (self.harga + harga_pajak) * jumlah_beli

    def tampilkan_struk(self, no, jumlah_beli):
        pajak_rp = self.harga * self.pajak
        subtotal = self.hitung_subtotal(jumlah_beli)

        print(f"{no}. [{self.kategori.upper()}] {self.nama} | {self.spesifikasi}")
        print(f"   Harga Dasar: Rp {self.harga:,.0f} | Pajak({int(self.pajak*100)}%): Rp {pajak_rp:,.0f}")
        print(f"   Beli: {jumlah_beli} unit | Subtotal: Rp {subtotal:,.0f}")

        return subtotal


# =========================================================================================================
#                                       SETUP DATA (ADMIN)
# =========================================================================================================
print("--- SETUP DATA ---")

laptop = Produk(
    "Laptop",
    "ROG Zephyrus",
    "Proc: Ryzen 9",
    20_000_000,
    0.10
)

smartphone = Produk(
    "Smartphone",
    "iPhone 13",
    "Cam: 12MP",
    15_000_000,
    0.05
)

laptop.tambah_stok(10)
smartphone.tambah_stok(-5)
smartphone.tambah_stok(20)

# ===============================================================================================
#                                   TRANSAKSI USER
# ===============================================================================================
print("\n--- STRUK TRANSAKSI ---")

total = 0
total += laptop.tampilkan_struk(1, 2)
total += smartphone.tampilkan_struk(2, 1)

print("----------------------------------------")
print(f"TOTAL TAGIHAN: Rp {total:,.0f}")
