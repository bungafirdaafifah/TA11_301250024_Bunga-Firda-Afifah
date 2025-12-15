nama = input("masukan nama: ")
nim = int(input("masukan nim: "))
prodi = input("masukan prodi: ")

with open("biodata.txt", "w") as file:
    file.write(f" {nama},{nim},{prodi}")
    file.close

print("\nData berhasil disimpan ke biodata.txt\n")

file = open("biodata.txt", "r")
data = file.read()
file.close()

nama, nim, prodi = data.split(",")

print("Nama :", nama)
print("NIM  :", nim)
print("Prodi:", prodi)