import csv
import os
import time as dt

from barang import stok_barang, tambah_barang, jual_barang
from lolologin import login_admin

def main_menu():
    while True:
        print('='*70)
        print("--- Selamat Datang di Kios Plastik Afif Murtadho ---".center(70))
        print("Sistem Stock Opname Barang Gudang Supermarket".center(70))
        print('='*70)
        print('')

        print("1. Pencarian Stok Barang")
        print("2. Stok Barang")
        print("3. Jual Barang")
        print("4.login admin")
        print("0. Keluar")
        print('')

        menu_awal = input("Pilih Menu :")

        if menu_awal == '1':
            stok_barang()
        elif menu_awal == '2':
            tambah_barang()
            
        elif menu_awal == '3':
            jual_barang()
        elif menu_awal == '4':
            login_admin
        elif menu_awal == '0':
            print("Terima Kasih dan Selamat Bekerja!")
            exit()
            
        else:
            print("Pilihan Tidak Valid")
        os.system('pause')


# def searching_book_title():
#     while True:
#         keyword = input("\nMasukkan Nama barang yang Ingin Dicari : ").lower()

#         search_result = []

#         for kunci_barang, information in barang.items():
#             if keyword in information["judul"].lower():
#                 search_result.append((kunci_barang, information))

#         if not search_result:
#             print("Buku Dengan Judul yang Anda Cari Tidak Tersedia!")
#             choose_choice = str(input("Kembali ke Menu Utama? (Y/N) : ")).lower()

#             if choose_choice != "y":
#                 print("Harap Pilih Pilihan yang Tersedia!")
#             else:
#                 os.system('cls')
#                 student_menu():
#         else:
#             print("Daftar Buku Yang Anda Cari :\n")
#             for code, book in search_result:
#                 print("Kode =",code)
#                 print("Judul =",book["Judul"])
#                 print("Penerbit =",book["Penerbit"])
#                 print("Kategori =",book["Kategori"])
#                 print("Tahun Terbit =",book["Tahun_Terbit"])
#                 print("Jumlah Buku =",book["Jumlah_buku"],"\n")




def membuat_file(filename):
    with open(filename, mode='w', newline='') as file:
        header = ['Kode_barang,nama_barang,harga_barang;']

        writer = csv.DictReader(filename)

        writer.writeheader()
        writer.writerrows(file)


main_menu()

# def pencarian_barang():
    