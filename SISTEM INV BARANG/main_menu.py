import os

def main_menu_awal():
    while True:
        os.system('cls')
        print('='*60)
        print("--- Selamat Datang di Sistem Inventory ---".center(60))
        print(" Kelompok 4 ".center(60))
        print('='*60)
        print('')

        print("[1] Stok Barang")
        print("[2] Laporan Barang")
        print("[0] Keluar")
        print('')

        menu_awal = input("Pilih Menu :")

        if menu_awal == '1':
            main_menu_stok_barang()
        elif menu_awal == '2':
            main_menu_laporan_barang()
        elif menu_awal == '0':
            keluar = input("apakah kamu yakin keluar dari sistem [y/t]?:  ")
            if keluar == 'y':
                print("Terima Kasih dan Selamat Bekerja!")
                exit()
            elif keluar =='t':
                main_menu_awal()
            else:
                print("input salah")
        else:
            print("Pilihan Tidak Valid")

def main_menu_stok_barang():
    while True:
        os.system('cls')
        print('='*60)
        print(' - Stok Barang - '.center(60))
        print('='*60)
        print('')
        
        print('[1] Tampilkan Daftar Stok')
        print('[2] Cari Stok Barang')
        print('[3] Tambah Barang')
        print('[4] Jual Barang')
        print('[0] Keluar')
        print('')
        
        pilihan_menu = input('Masukkan pilihan: ')
        
        from stok_barangg import datfar_barang, cari_barang, tambah_barang, jual_barang

        if pilihan_menu == '1':
            datfar_barang('barang.csv')
        elif pilihan_menu == '2':
            cari_barang('barang.csv')
        elif pilihan_menu == '3':
            tambah_barang('barang.csv')
        elif pilihan_menu == '4':
            jual_barang('barang.csv')
        elif pilihan_menu == '0':
            print('Kebali ke menu awal!')
            main_menu_awal()
        else:
            print('Input salah')
        os.system('pause')
    

def main_menu_laporan_barang():
    while True:
        os.system('cls')
        print('='*60)
        print(' - Laporan Barang - '.center(60))
        print('='*60)
        print('')
        
        print('[1] Laporan Barang')
        print('[2] Chart')
        print('[0] Keluar')
        print('')
        
        pilihan_menu = input('Masukkan pilihan: ')
        from stok_barangg import datfar_barang, cari_barang, tambah_barang, jual_barang
        
        if pilihan_menu == '1':
            datfar_barang('barang.csv')
        elif pilihan_menu == '2':
             cari_barang('barang.csv')
        elif pilihan_menu == '3':
             tambah_barang('barang.csv')
        elif pilihan_menu == '4':
             jual_barang('barang.csv')
        elif pilihan_menu == '0':
            print('Keluar dari sistem!')
            break
        else:
            print('Input salah')
        os.system('pause')

main_menu_awal()