# Soal 4 - Jumlah Bilangan Prima dalam Sebuah Range
# Baca instruksi lengkap di README.md pada folder ini.

lower = int(input("Masukkan batas bawah: "))
upper = int(input("Masukkan batas atas: "))

# TODO: cek apakah range valid, lalu cetak jumlah semua bilangan prima
#       dari lower sampai upper (lower dan upper ikut dihitung)

total = 0

if lower < upper and lower>=0 :
  for number in range(lower, upper+1):
    for i in range(2, number+1):
      if number % i != 0:
        # print(number)
        # print("masuk sini")
        continue
      elif number == i:
        print(number)
        total += number 
        break
      elif number % i == 0:
        # print("number", number)
        # print("i", i)
        break
  print("Sum of all prime numbers: ", total)

else:
  print("range not valid")