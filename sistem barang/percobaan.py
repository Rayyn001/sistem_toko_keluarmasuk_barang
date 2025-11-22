import csv
import time

def catat_barang_terjual(log_filename, code, nama, kategori, harga, jumlah):
    timestamp = time.strftime("%Y-%m-%d %H:%M:%S")
    with open(log_filename, mode='a', newline='') as file:
        writer = csv.writer(file, delimiter=',')
        writer.writerow([timestamp, code, nama, kategori, harga, jumlah])

def jual_barang(filename, log_filename):
    print("="*30)
    code_barang = input("Masukkan Kode Barang: ") #kode barang yang akan dijual
    jumlah = int(input("Masukkan Jumlah yang Dijual: ")) #

    barang_list = []
    with open(filename, mode='r') as file:
        reader = csv.DictReader(file)
        for row in reader:
            barang_list.append(row)

    barang_terjual = False
    for barang in barang_list:
        if barang['code'] == code_barang:
            if int(barang['jumlah']) >= jumlah:
                barang['jumlah'] = str(int(barang['jumlah']) - jumlah)
                print("Penjualan berhasil!")
                barang_terjual = True
                catat_barang_terjual(log_filename, barang['code'], barang['Nama'], barang['kategori'], barang['harga'], jumlah)
            else:
                print("Stok barang tidak cukup.")
            break

    if not barang_terjual:
        print("Barang tidak ditemukan atau stok tidak cukup.")

    with open(filename, mode='w', newline='') as file:
        header = ['code', 'Nama', 'kategori', 'harga', 'jumlah']
        writer = csv.DictWriter(file, fieldnames=header)
        writer.writeheader()
        writer.writerows(barang_list)

jual_barang('barang.csv', 'log_penjualan.csv')
