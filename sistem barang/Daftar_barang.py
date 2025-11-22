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





