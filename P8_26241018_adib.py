nama = input("Masukkan nama: ")
nim = input("Masukkan NIM: ")

print("======ANALISIS NIM======")
dua_digit = nim[-2:]
angka = int(dua_digit)
print("Nama:", nama.title())
print("NIM:", nim)
print("Dua digit akhir:", dua_digit)
if angka % 2 == 0:
    print("Jenis Bilangan: genap.")
else:
    print("Jenis Bilangan: ganjil.")
if angka >= 50:
    print("Kategori Angka: 50.")
else:
    print("Kategori Angka: Kurang dari 50.")