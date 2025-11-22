import csv
import time as datetime
import os

def create_akun(filename):
 
    data = [
        {'id':'1','Username':'awangga','Password':'awang123'},
        {'id':'2','Username':'novandra','Password':'novandra234'},
        {'id':'3','Username':'varhane','Password':'varhane345'}
    ]
    # header = ["Time, username, password, status"]
    with open(filename,mode='w',newline='') as file:
        header = ['id','Username','Password']
        writer = csv.DictWriter(file, fieldnames=header)
        writer.writeheader()
        writer.writerows(data)
create_akun('akun.csv')
 
def catat_login(log_filename, username, password, status):
    timestamp = datetime.strftime("%Y-%m-%d %H:%M:%S")
    with open(log_filename, mode='a', newline='') as file:
        writer = csv.DictWriter(file)
        writer = csv.writer(file,delimiter=',' )
        writer.writerow([timestamp, username, password, status])

def login_admin(filename,log_login):
    username = input("Masukan Username : ")
    password = input("Masukan Password : ")
    with open(filename,mode='r') as file:
        header = ['Time', 'username', 'password', 'status']
        reader =  csv.DictReader(file,delimiter=',')
        
        for row in reader:
            if row['Username'] == username and row ['Password'] == password:
                print('login sukses')
                catat_login(log_login, username, password, 'sukses')
                return
        else:
            print("login Gagal")
            catat_login(log_login, username, password, 'gagal')
os.system('cls')       
login_admin('akun.csv','log_login_access.csv')

#Perbatasan main Menu--------------------------------------------------------------------

from barang import stok_barang, tambah_barang, jual_barang

def main_menu():
    while True:
        print('='*70)
        print("--- Selamat Datang di Sistem  ---".center(70))
        print("Sistem Stock Opname Barang Gudang Supermarket".center(70))
        print('='*70)
        print('')

        print("1. Pencarian Stok Barang")
        print("2. Stok Barang")
        print("3. Jual Barang")
        print("0. Keluar")
        print('')

        menu_awal = input("Pilih Menu :")

        if menu_awal == '1':
            stok_barang()
        elif menu_awal == '2':
            tambah_barang()
            
        elif menu_awal == '3':
            jual_barang()
        elif menu_awal == '0':
            print("Terima Kasih dan Selamat Bekerja!")
            break
        else:
            print("Pilihan Tidak Valid")
        os.system('pause')

def membuat_file(filename):
    with open(filename, mode='w', newline='') as file:
        header = ['']


main_menu()

#Stok Barang----------------------------------------------------------------------------

import csv

def stok_barang(filename):
    print("-" * 40)
    print("Menu Stok Barang".center(40))
    print("-" * 40)
    with open(filename, mode='w', newline='') as file:
        header = ['code', 'Nama', 'kategori', 'harga', 'jumlah']
        writer = csv.DictWriter(file, fieldnames=header)
        writer.writeheader()
        writer.writerows(coba_barang)

coba_barang = [
    {'code': '01', 'Nama': 'Sabun', 'kategori': 'Body', 'harga': 3000, 'jumlah': 20},
    {'code': '02', 'Nama': 'Pertamax', 'kategori': 'Kebutuhan', 'harga': 12100, 'jumlah': 20},
    {'code': '03', 'Nama': 'Beras', 'kategori': 'Makanan Pokok', 'harga': 3000, 'jumlah': 35},
    {'code': '04', 'Nama': 'Beras', 'kategori': 'Makanan Pokok', 'harga': 9000, 'jumlah': 30},
    {'code': '05', 'Nama': 'Gula', 'kategori': 'Makanan Pokok', 'harga': 16000, 'jumlah': 28},
    {'code': '06', 'Nama': 'Garam', 'kategori': 'Makanan Pokok', 'harga': 4000, 'jumlah': 53},
    {'code': '07', 'Nama': 'Tepung', 'kategori': 'Makanan Pokok', 'harga': 6000, 'jumlah': 40},
    {'code': '08', 'Nama': 'Minyak goreng', 'kategori': 'Makanan Pokok', 'harga': 17000, 'jumlah': 90},
    {'code': '09', 'Nama': 'Sayuran', 'kategori': 'Produk Segar', 'harga': 5000, 'jumlah': 59},
    {'code': '10', 'Nama': 'Buah-buahan', 'kategori': 'Produk Segar', 'harga': 20000, 'jumlah': 14},
    {'code': '11', 'Nama': 'Daging (ayam, sapi, ikan)', 'kategori': 'Produk Segar', 'harga': 15000, 'jumlah': 110},
    {'code': '12', 'Nama': 'Telur', 'kategori': 'Produk Segar', 'harga': 28000, 'jumlah': 100},
    {'code': '13', 'Nama': 'Roti', 'kategori': 'Makanan dan Minuman Siap Saji', 'harga': 15000, 'jumlah': 50},
    {'code': '14', 'Nama': 'Mie instan', 'kategori': 'Makanan dan Minuman Siap Saji', 'harga': 3500, 'jumlah':200},
    {'code': '15', 'Nama': 'Sarden', 'kategori': 'Makanan dan Minuman Siap Saji', 'harga': 3000, 'jumlah': 80},
    {'code': '16', 'Nama': 'Minuman ringan (soda, jus)', 'kategori': 'Makanan dan Minuman Siap Saji', 'harga': 8000, 'jumlah': 14},
    {'code': '17', 'Nama': 'Air mineral', 'kategori': 'Makanan dan Minuman Siap Saji', 'harga': 3000, 'jumlah': 50},
    {'code': '18', 'Nama': 'Kecap', 'kategori': 'Bahan Masakan dan Bumbu', 'harga': 4000, 'jumlah': 51},
    {'code': '19', 'Nama': 'Saus', 'kategori': 'Bahan Masakan dan Bumbu', 'harga': 3000, 'jumlah': 70},
    {'code': '20', 'Nama': 'Royco', 'kategori': 'Bahan Masakan dan Bumbu', 'harga': 1000, 'jumlah': 40},
    {'code': '21', 'Nama': 'slay nanas', 'kategori': 'Bahan Masakan dan Bumbu', 'harga': 20000, 'jumlah': 50},
    {'code': '22', 'Nama': 'Susu (cair, bubuk, UHT)', 'kategori': 'Produk Susu dan Olahannya', 'harga': 10000, 'jumlah': 45},
    {'code': '23', 'Nama': 'Keju', 'kategori': 'Produk Susu dan Olahannya', 'harga': 11000, 'jumlah': 50},
    {'code': '24', 'Nama': 'Yogurt', 'kategori': 'Produk Susu dan Olahannya', 'harga': 6000, 'jumlah': 59},
    {'code': '25', 'Nama': 'Mentega', 'kategori': 'Produk Susu dan Olahannya', 'harga': 9000, 'jumlah': 37},
    {'code': '26', 'Nama': 'Sabun mandi', 'kategori': 'Perlengkapan Kebersihan', 'harga': 4000, 'jumlah': 50},
    {'code': '27', 'Nama': 'Sampo', 'kategori': 'Perlengkapan Kebersihan', 'harga': 8100, 'jumlah': 41},
    {'code': '28', 'Nama': 'Detergen', 'kategori': 'Perlengkapan Kebersihan', 'harga': 7800, 'jumlah': 38},
    {'code': '29', 'Nama': 'Wipol', 'kategori': 'Perlengkapan Kebersihan', 'harga': 9000, 'jumlah': 59},
    {'code': '30', 'Nama': 'Tisu', 'kategori': 'Perlengkapan Kebersihan', 'harga': 6500, 'jumlah': 40},
    {'code': '31', 'Nama': 'Alat tulis (pena, pensil, buku)', 'kategori': 'Produk Rumah Tangga Lainnya', 'harga': 3000, 'jumlah': 30},
    {'code': '32', 'Nama': 'Perlengkapan dapur (panci, wajan)', 'kategori': 'Produk Rumah Tangga Lainnya', 'harga': 30000, 'jumlah': 20},
    {'code': '33', 'Nama': 'Perlengkapan mandi (sikat gigi, pasta gigi)', 'kategori': 'Produk Rumah Tangga Lainnya', 'harga': 8500, 'jumlah': 30},
    {'code': '34', 'Nama': 'Lampu', 'kategori': 'Produk Rumah Tangga Lainnya', 'harga': 17500, 'jumlah': 30},
    {'code': '35', 'Nama': 'Keripik', 'kategori': 'Makanan Ringan dan Camilan', 'harga': 6800, 'jumlah': 30},
    {'code': '36', 'Nama': 'Biskuit', 'kategori': 'Makanan Ringan dan Camilan', 'harga': 10500, 'jumlah': 39},
    {'code': '37', 'Nama': 'Permen', 'kategori': 'Makanan Ringan dan Camilan', 'harga': 500, 'jumlah': 40},
    {'code': '38', 'Nama': 'Kacang-kacangan', 'kategori': 'Makanan Ringan dan Camilan', 'harga': 3500, 'jumlah':44},
    {'code': '39', 'Nama': 'Obat-obatan umum (paracetamol, vitamin)', 'kategori': 'Produk Kesehatan dan Perawatan Diri', 'harga': 3500, 'jumlah': 23},
    {'code': '40', 'Nama': 'Plester', 'kategori': 'Produk Kesehatan dan Perawatan Diri', 'harga': 5200, 'jumlah': 129},
    {'code': '41', 'Nama': 'Deodoran', 'kategori': 'Produk Kesehatan dan Perawatan Diri', 'harga': 11600, 'jumlah': 90},
    {'code': '42', 'Nama': 'Lotion', 'kategori': 'Produk Kesehatan dan Perawatan Diri', 'harga': 18500, 'jumlah': 75},
]
stok_barang('barang.csv')

def tambah_barang(filename):
    code_barang = input("Masukkan Code Barang: ")
    nama_barang = input("Masukkan Nama Barang: ")
    kategori_barang = input("Masukkan Kategori Barang: ")
    harga_barang = int(input("Masukkan Harga Barang: "))
    jumlah_barang = int(input("Masukkan Jumlah Barang: "))
    
    barang_baru = [{'code': code_barang, 'Nama': nama_barang, 'kategori': kategori_barang, 'harga': harga_barang, 'jumlah': jumlah_barang}]
    print(f"Barang baru: {barang_baru}")
    
    with open(filename, mode='a', newline='') as file:
        header = ['code', 'Nama', 'kategori', 'harga', 'jumlah']
        writer = csv.DictWriter(file, fieldnames=header)
        writer.writerows(barang_baru)

    print("Barang telah ditambahkan")

tambah_barang('barang.csv')

#Cari Barang-------------------------------------------------------------------------------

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

#tambah Stok---------------------------------------------------------------------------------------

#Jual Barang---------------------------------------------------------------------------------------

import csv

def jual_barang(filename):
    print("="*40)
    code_barang = input("Masukkan Kode Barang: ")
    jumlah = int(input("Masukkan Jumlah yang Dijual: "))

    barang_list = []
    with open(filename, mode='r') as file:
        reader = csv.DictReader(file)
        for row in reader:
            barang_list.append(row) #Menambahkan

    for barang in barang_list:
        if barang['code'] == code_barang:
            if int(barang['jumlah']) >= jumlah:
                barang['jumlah'] = str(int(barang['jumlah']) - jumlah)
                print("Penjualan berhasil!")
            else:
                print("Stok barang tidak cukup.")
            break

    with open(filename, mode='w', newline='') as file:
        header = ['code', 'Nama', 'kategori', 'harga', 'jumlah']
        writer = csv.DictWriter(file, fieldnames=header)
        writer.writeheader()
        writer.writerows(barang_list)

jual_barang('barang.csv')

#Struk Barang-------------------------------------------------------------------------------------------
