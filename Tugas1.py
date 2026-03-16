import random
from datetime import datetime

makanan = ["Bakso", "Mie Ayam", "Sate", "Nasi Goreng", "Ayam Geprek"]
print("Program Rekomendasi Makanan")
nama = input("Masukkan nama kamu: ")

sekarang = datetime.now()
print("Waktu akses:", sekarang)

jumlah = int(input("Berapa rekomendasi makanan yang kamu inginkan? "))

if jumlah > len(makanan):
    print("Jumlah terlalu banyak, maksimal:", len(makanan))
else:
    print("\nRekomendasi makanan untuk", nama)

    for i in range(jumlah):
        pilihan = random.choice(makanan)
        print("-", pilihan)