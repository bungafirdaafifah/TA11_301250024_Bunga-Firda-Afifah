# Program Input Nilai Mahasiswa + Simpan & Baca File
# File: nilai_mahasiswa.txt

def hitung_rata(t, u, a):
    return (t + u + a) / 3

# 1. Input jumlah mahasiswa
jml = int(input("Masukkan jumlah mahasiswa: "))

# 2. Input data mahasiswa dan simpan ke file
with open("nilai_mahasiswa.txt", "w") as f:
    for i in range(jml):
        print(f"\nData mahasiswa ke-{i+1}")
        nama = input("Nama       : ")
        tugas = float(input("Nilai Tugas: "))
        uts = float(input("Nilai UTS  : "))
        uas = float(input("Nilai UAS  : "))

        # Format penyimpanan: Nama,Tugas,UTS,UAS
        f.write(f"{nama},{tugas},{uts},{uas}\n")

print("\nData telah disimpan ke nilai_mahasiswa.txt")

# 3. Baca kembali file dan tampilkan rekap
print("\n=== REKAP NILAI MAHASISWA ===")
print(f"{'Nama':10} {'Tugas':6} {'UTS':6} {'UAS':6} {'Rata2'}")

with open("nilai_mahasiswa.txt", "r") as f:
    for baris in f:
        nama, tugas, uts, uas = baris.strip().split(",")
        tugas = float(tugas)
        uts = float(uts)
        uas = float(uas)
        rata = hitung_rata(tugas, uts, uas)

        print(f"{nama:10} {tugas:6.0f} {uts:6.0f} {uas:6.0f} {rata:.2f}")
