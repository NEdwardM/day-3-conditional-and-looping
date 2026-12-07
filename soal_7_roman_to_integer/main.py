# Soal 1 - Roman to Integer
# Baca instruksi lengkap di README.md pada folder ini.

# Kamus konversi ini didefinisikan di level global (di luar fungsi apa pun).
ROMAN_VALUES = {
    "I": 1,
    "V": 5,
    "X": 10,
    "L": 50,
    "C": 100,
    "D": 500,
    "M": 1000,
}

# s = "III"
s = str(input())
pos = len(s)

total = 0

def roman_to_int(s):
  global total
  for i in range(pos-1):
    if s[i] != s[i+1]:
      if ROMAN_VALUES[s[i]]<ROMAN_VALUES[s[i+1]]:
        total = total - ROMAN_VALUES[s[i]]
        # print(total)
      else:
        total = total + ROMAN_VALUES[s[i]]
        # print(total)
    else:
      total = total + ROMAN_VALUES[s[i]]
      # print(total)
  total = total + ROMAN_VALUES[s[-1]]
  # print(total)

roman_to_int(s)
print(total)