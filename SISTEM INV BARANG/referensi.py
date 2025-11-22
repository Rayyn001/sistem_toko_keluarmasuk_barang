import os

def main_menu(filename):
    while True:
        os.system('cls' if os.name == 'nt' else 'clear')
        print('='*60)
        print("--- Selamat Datang di Sistem Inventory ---".center(60))
        print(" Kelompok 4 ".center(60))
        print('='*60)
        print('')

        print("[1] Stok Barang")
        print("[2] Laporan Barang")
        print("[0] Keluar")
        print('')

        menu_awal = input("Pilih Menu: ")

        if menu_awal == '1':
            main_menu_stok_barang(filename)
        elif menu_awal == '2':
            main_menu_laporan_barang(filename)
        elif menu_awal == '0':
            print("Terima Kasih dan Selamat Bekerja!")
            break
        else:
            print("Pilihan Tidak Valid")
        os.system('pause' if os.name == 'nt' else 'read -n 1 -s -r -p "Press any key to continue..."')

def main_menu_stok_barang(filename):
    from stok_barangg import datfar_barang, cari_barang, tambah_barang, jual_barang
    
    while True:
        os.system('cls' if os.name == 'nt' else 'clear')
        print('='*60)
        print(' - Daftar Stok Barang - '.center(60))
        print('='*60)
        print('')
        
        print('[1] Tampilkan Daftar Stok')
        print('[2] Cari Stok Barang')
        print('[3] Tambah Barang')
        print('[4] Jual Barang')
        print('[0] Keluar')
        print('')
        
        pilihan_menu = input('Masukkan pilihan: ')
        
        if pilihan_menu == '1':
            datfar_barang(filename)
        elif pilihan_menu == '2':
            cari_barang(filename)
        elif pilihan_menu == '3':
            tambah_barang(filename)
        elif pilihan_menu == '4':
            jual_barang(filename)
        elif pilihan_menu == '0':
            print('Keluar dari sistem!')
            break
        else:
            print('Input salah')
        os.system('pause' if os.name == 'nt' else 'read -n 1 -s -r -p "Press any key to continue..."')

def main_menu_laporan_barang(filename):
    from stok_barangg import datfar_barang, cari_barang, tambah_barang, jual_barang
    
    while True:
        os.system('cls' if os.name == 'nt' else 'clear')
        print('='*60)
        print(' - Menu Laporan Barang - '.center(60))
        print('='*60)
        print('')
        
        print('[1] Laporan Barang')
        print('[2] Chart')
        print('[0] Keluar')
        print('')
        
        pilihan_menu = input('Masukkan pilihan: ')
        
        if pilihan_menu == '1':
            datfar_barang(filename)
            return
        elif pilihan_menu == '2':
            cari_barang(filename)
        elif pilihan_menu == '3':
            tambah_barang(filename)
        elif pilihan_menu == '4':
            jual_barang(filename)
            return
        elif pilihan_menu == '0':
            print('Keluar dari sistem!')
            break
        else:
            print('Input salah')
        os.system('pause' if os.name == 'nt' else 'read -n 1 -s -r -p "Press any key to continue..."')

main_menu(filename='nama_file.csv')
