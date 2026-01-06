# soal 1
def penjumlahan(a, b):
    return a + b

def pengurangan(a, b):
    return a - b

def perkalian(a, b):
    return a * b

def pembagian(a, b):
    if b != 0:
        return a / b
    else:
        return "Tidak bisa dibagi nol"

kalkulator = {}

while True:
    print("\nmenu kalkulator")
    print("1. penjumlahan")
    print("2. pengurangan")
    print("3. perkalian")
    print("4. pembagian")
    print("5. keluar")

    pilihan = input("masukkan pilihan 1 - 5 : ")

    if pilihan in ["1", "2", "3", "4"]:
        a = float(input("masukkan angka pertama: "))
        b = float(input("masukkan angka kedua: "))

    if pilihan == "1":
        hasil = penjumlahan(a, b)
        print("Hasil penjumlahan:", hasil)
        kalkulator["penjumlahan"] = hasil

    elif pilihan == "2":
        hasil = pengurangan(a, b)
        print("Hasil pengurangan:", hasil)
        kalkulator["pengurangan"] = hasil

    elif pilihan == "3":
        hasil = perkalian(a, b)
        print("Hasil perkalian:", hasil)
        kalkulator["perkalian"] = hasil

    elif pilihan == "4":
        hasil = pembagian(a, b)
        print("Hasil pembagian:", hasil)
        kalkulator["pembagian"] = hasil

    elif pilihan == "5":
        print("keluar dari kalkulator.")
        break

