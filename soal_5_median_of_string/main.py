# Soal 4: Median of String
# Baca instruksi lengkap di README.md pada folder ini.

s = input()

# Tulis kodemu di bawah ini.
# 1. Urutkan dulu karakter-karakter pada s.
# 2. Tampilkan karakter tengah (median) dari hasil urutan tersebut dengan print().

# s = " APpe 1a23"


s_urut = sorted(s)

# print(s_urut)

jumlah = len(s_urut)

median = int(jumlah/2)
median1 = int(median + 1)

if jumlah % 2 == 0:
    # print(median, median1)
    print(s_urut[median], s_urut[median1])
#   print(s_urut[median], s_urut[median1])

else:
    median = jumlah/2
    # print(int(median1))
    print(s_urut[median1])
#   print(s_urut[median])


