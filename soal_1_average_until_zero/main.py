# Soal 2 - Rata-rata Sampai Angka 0
# Baca instruksi lengkap di README.md pada folder ini.

# TODO: minta bilangan bulat berulang kali sampai user memasukkan 0,
#       lalu cetak rata-ratanya (angka 0 tidak ikut dihitung)

# Write a program to repeatedly ask the user for an integer until 0 is entered. 
# Then, print the average  of all entered integers, excluding 0.

jumlah = 0
banyak_data = 0

first = int(input())

if first != 0:
    jumlah += first
    banyak_data += 1 

    number = -1

    while number != 0:
      number = int(input())
      jumlah += number
      banyak_data += 1
    else:
        print("average = ", jumlah/(banyak_data - 1))

else:
    print("no data")
