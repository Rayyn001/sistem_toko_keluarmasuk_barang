import csv

def jual_barang(filename):
    print("="*40)
    code_barang = input("Masukkan Kode Barang: ")
    jumlah = int(input("Masukkan Jumlah yang ingin Dijual : "))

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

