
import csv
import os

# TAMPIL DAFTAR BARANG
def menu_daftar_barang(filename):
    while True:
        os.system('cls')
        print('='*60)
        print(' - Daftar Stok Barang - '.center(60))
        print('='*60)
        print('')
        
        print('[1] Tampilkan Daftar Stok')
        print('[2] Cari Stok Barang')
        print('[0] Keluar')
        
        pilihan_menu = input('Masukkan pilihan: ')
        
        if pilihan_menu == '1':
           menu_daftar_barang(filename)
        elif pilihan_menu == '2':
            cari_barang(filename)
        elif pilihan_menu == '0':
            print('Keluar dari sistem!')
            break
        else:
            print('Input salah')
        os.system('pause')

def lihat_barang(filename):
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
            if  str(row['nama'].lower() == input_barang) or\
                str(row['kategori'].lower() == input_barang):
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

# || #

# import os
# import csv
# import datetime as dt

# def main_menu():
#     while True:
#         print('='*70)
#         print("--- Selamat Datang di Kios Plastik Afif Murtadho ---".center(70))
#         print("Sistem Stock Opname Barang Gudang Supermarket".center(70))
#         print('='*70)
#         print('')

#         print("[1] Pencarian Stok Barang")
#         print("[2] Stok Barang")
#         print("[3] Jual Barang")
#         print("[0] Keluar")
#         print('')

#         menu_awal = input("Pilih Menu :")

#         if menu_awal == '1':
#             stok_barang()
#         elif menu_awal == '2':
#             print("apayak")
            
#         elif menu_awal == '3':
#             jual_barang()
#         elif menu_awal == '0':
#             print("Terima Kasih dan Selamat Bekerja!")
#             break
#         else:
#             print("Pilihan Tidak Valid")
#         os.system('pause')

# # MENU DAFTAR STOK BARANG
# def lihat_barang(filename):
#     with open(filename,mode='r') as file:
#         reader=csv.reader(file)
#         for row in reader:
#             print(row)
# lihat_barang('barang.csv')

# # MENU CARI STOK BARANG
# def stok_barang():
#     while True:
#         print("-"*40)
#         print("Menu Stok Barang".center(40))
#         print("-"*40)
#         print("Anda berhasil melihat stok barang")

# def lihat_barang(filename):
#     with open(filename,mode='r') as file:
#         reader=csv.reader(file)
#         for row in reader:
#             print(row)
# lihat_barang('barang.csv')

# stok_barang()
    



# main_menu()