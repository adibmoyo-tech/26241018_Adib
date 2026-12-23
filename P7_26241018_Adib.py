Nama = input("Masukkan nama: ")
Nim = input("Masukkan Nim: ")

print("======MANIPULASI STRING======")

print("Nama:", Nama.upper())
print("Nama:", Nama.title())
print("Panjang Nama:", len(Nama))
print("Huruf Pertama:", Nama[0])
print("Huruf Terakhir:", Nama[-1])
print("Awal NIM:", Nim[:2])
print("Akhir NIM:", Nim[-2:])
print("NIM Diulangi:", Nim * 2)
