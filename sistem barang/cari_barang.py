import csv
import os

# TAMPIL DAFTAR BARANG
def menu_daftar_barang(filename):
    while True:
        os.system('cls')
        print('='*40)
        print(' - Daftar Stok Barang - '.center(40))
        print('='*40)
        print('')
        
        print('[1] Tampilkan Daftar Stok')
        print('[2] Cari Stok Barang')
        print('[0] Keluar')
        
        pilihan_menu = input('Masukkan pilihan: ')
        
        if pilihan_menu == '1':
            daftar_barang(filename)
        elif pilihan_menu == '2':
            cari_barang(filename)
        elif pilihan_menu == '0':
            print('Keluar dari sistem!')
            break
        else:
            print('Input salah')
        os.system('pause')

def daftar_barang(filename):
    os.system('cls')
    with open(filename, mode='r') as file:
        reader = csv.reader(file)

        print('='*40)
        print('- Daftar Stok Barang -'.center(40))
        print('='*40)

        for row in reader:
            print(row)

        print('='*40)

# CARI BARANG
def cari_barang(filename):
    barang = []
    with open(filename, mode="r") as file:
        reader = csv.DictReader(file)
        for row in reader:
            barang.append(row)

        input_barang = input("Cari Barang atau Kategori : ").strip().lower()

        ketemu = []

        indeks = 0
        for row in barang:
            if  (row['nama'].lower() == input_barang) or\
                (row['kategori'].lower() == input_barang):
                ketemu = barang[indeks]
                
            indeks = indeks + 1

        if len(ketemu) > 0:
            print("DATA DITEMUKAN: ")
            print(f"Nama: {ketemu['nama']}")
            print(f"Kategori: {ketemu['kategori']}")
        else:
            print("Barang tidak ditemukan")

filename = 'barang.csv'

menu_daftar_barang(filename)