import csv
import os
def total_harga_kasir(daftar_beli):
    total_harga = 0
    for item in daftar_beli:
        total_harga += item['harga'] * item['jumlah']
    return total_harga

def penjumlahan_barang(name_file):
    daftar_beli = []
    with open(name_file, mode = 'r') as file:
        reader = csv.DictReader(file)
        for i in reader:
            print(i)

os.system('cls')
nama_file = input('masukan nama barang: ')
daftar_beli = penjumlahan_barang(nama_file)
total_harga = total_harga_kasir(daftar_beli)
print(f'total harga: {total_harga}')

