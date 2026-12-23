nama = input("Masukkan nama mahasiswa: ")
nim = input("Masukkan NIM: ")

tugas = float(input("Masukkan nilai tugas: "))
uts = float(input("Masukkan nilai UTS: "))
uas = float(input("Masukkan nilai UAS: "))
kehadiran = float(input("Masukkan persentase kehadiran: "))

lulus_nilai = nilai_akhir >= 60
rajin_hadir = kehadiran >= 75

memenuhi_syarat = lulus_nilai and rajin_hadir

if nilai_akhir >= 85:
    predikat = "A"
    keterangan = "Sangat Baik"
elif nilai_akhir >= 75:
    predikat = "B"
    keterangan = "Baik"
elif nilai_akhir >= 60:
    predikat = "C"
    keterangan = "Cukup"
elif nilai_akhir >= 40:
    predikat = "D"
    keterangan = "Kurang"
else:
    predikat = "E"
    keterangan = "Sangat Kurang"

print("Nama Mahasiswa :", nama)
print("NIM            :", nim)
print("Nilai Tugas    :", tugas)
print("Nilai UTS      :", uts)
print("Nilai UAS      :", uas)
print("Kehadiran      :", kehadiran, "%")
print("Nilai Akhir    :", nilai_akhir)
print("Predikat       :", predikat)
print("Keterangan     :", keterangan)

if memenuhi_syarat:
    print("Status         : LULUS")
else:
    print("Status         : TIDAK LULUS")