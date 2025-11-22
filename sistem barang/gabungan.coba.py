import csv
import time
import os
import platform

# Fungsi untuk membuat akun
def create_akun(filename):
    data = [
        {'id': '1', 'Username': 'awangga', 'Password': 'awang123'},
        {'id': '2', 'Username': 'novandra', 'Password': 'novandra234'},
        {'id': '3', 'Username': 'varhane', 'Password': 'varhane345'}
    ]
    with open(filename, mode='w', newline='') as file:
        header = ['id', 'Username', 'Password']
        writer = csv.DictWriter(file, fieldnames=header)
        writer.writeheader()
        writer.writerows(data)

# Fungsi untuk mencatat log login
def catat_login(log_filename, username, password, status):
    timestamp = time.strftime("%Y-%m-%d %H:%M:%S")
    with open(log_filename, mode='a', newline='') as file:
        header = ['Time', 'Username', 'Password', 'Status']
        writer = csv.DictWriter(file, fieldnames=header)
        if file.tell() == 0:  # Periksa apakah file kosong
            writer.writeheader()
        writer.writerow({'Time': timestamp, 'Username': username, 'Password': password, 'Status': status})

# Fungsi untuk login admin
def login_admin(filename, log_login):
    username = input("Masukkan Username: ")
    password = input("Masukkan Password: ")
    with open(filename, mode='r') as file:
        reader = csv.DictReader(file, delimiter=',')
        for row in reader:
            if row['Username'] == username and row['Password'] == password:
                print('Login sukses')
                catat_login(log_login, username, password, 'sukses')
                return True
        print("Login gagal")
        catat_login(log_login, username, password, 'gagal')
        return False

# Fungsi untuk membersihkan layar
def clear_screen():
    if platform.system() == "Windows":
        os.system('cls')
    else:
        os.system('clear')

# Fungsi untuk menampilkan dan menambah stok barang
def stok_barang(filename):
    coba_barang = [
        {'code': '01', 'Nama': 'Sabun', 'kategori': 'Body', 'harga': 3000, 'jumlah': 20},
        {'code': '02', 'Nama': 'Pertamax', 'kategori': 'Kebutuhan', 'harga': 12100, 'jumlah': 20},
        # Tambahkan data barang lainnya...
    ]
    print("-" * 40)
    print("Menu Stok Barang".center(40))
    print("-" * 40)
    with open(filename, mode='w', newline='') as file:
        header = ['code', 'Nama', 'kategori', 'harga', 'jumlah']
        writer = csv.DictWriter(file, fieldnames=header)
        writer.writeheader()
        writer.writerows(coba_barang)
    print(f"Stok barang telah ditulis ke {filename}")

# Fungsi untuk menambah barang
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

# Fungsi untuk menjual barang (dummy function)
def jual_barang():
    print("Fitur penjualan barang (implementasi sesuai kebutuhan Anda)")

# Fungsi utama untuk menampilkan menu
def main_menu():
    while True:
        print('='*70)
        print("--- Selamat Datang di Sistem  ---".center(70))
        print("Sistem Stock Opname Barang Gudang Supermarket".center(70))
        print('='*70)
        print('')

        print("1. Pencarian Stok Barang")
        print("2. Tambah Stok Barang")
        print("3. Jual Barang")
        print("0. Keluar")
        print('')

        menu_awal = input("Pilih Menu: ")

        if menu_awal == '1':
            stok_barang('barang.csv')
        elif menu_awal == '2':
            tambah_barang('barang.csv')
        elif menu_awal == '3':
            jual_barang()
        elif menu_awal == '0':
            print("Terima Kasih dan Selamat Bekerja!")
            break
        else:
            print("Pilihan Tidak Valid")
        os.system('pause')

# Jalankan proses
clear_screen()
create_akun('akun.csv')
if login_admin('akun.csv', 'log_login_access.csv'):
    main_menu()
