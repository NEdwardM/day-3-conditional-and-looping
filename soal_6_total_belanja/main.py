# Soal 5: Total Belanja di Warung
# Baca instruksi lengkap di README.md pada folder ini.

# Daftar harga warung. JANGAN DIUBAH.
harga = {"nasi": 5000, "telur": 3000, "teh": 2000, "ayam": 12000}

total = 0

# Tulis kodemu di bawah ini.
# 1. Baca nama barang satu per satu dengan input() sampai pengguna mengetik "selesai".
# 2. Tambahkan harga barang ke total (abaikan barang yang tidak ada di daftar harga).
# 3. Setelah selesai, tampilkan total dengan print().

belanjaan = ["placeholder"]

while belanjaan[-1] != "selesai":
    item = input()
    belanjaan.append(item)#.lower())

# print(belanjaan[1:-1])

jumlah = len(belanjaan)

for barang in range(1, jumlah-1):
    # print(belanjaan[barang])
    if belanjaan[barang] in harga:
        total += harga[belanjaan[barang]]
        # print(harga[belanjaan[barang]])


print(total)

