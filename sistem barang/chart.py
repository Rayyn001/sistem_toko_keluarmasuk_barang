import matplotlib.pyplot as plt
import csv

def diagaram_garis(filename):
    tahun = []
    penjualan = []
    with open(filename, mode='r') as file:
        header='time,nama_barang,kategori,harga,jumlah'
        reader=csv.reader(file)
        for row in reader:
            tahun.append(row[0][:4])
            penjualan.append(int(row[4])* int(row[5]))


    plt.plot(tahun, penjualan, marker='0', color='green', linestyle="-")
    plt.title("Rekap Penjualan barang supermarket Kasir")
    plt.xlabel("Tahun")
    plt.ylabel("Penjualan")

    plt.show()

diagaram_garis('log_penjualan.csv')