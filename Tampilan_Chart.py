# import matplotlib.pyplot as plt
# import csv

# def diagaram_garis(filename):
#     tahun = []
#     penjualan = []
#     with open(filename, mode='r') as file:
#         header =['time','nama_barang','kategori','harga','jumlah']
        
#         writer = csv.DictWriter(file,fieldnames=header)
#         writer.writeheader()
        
#         reader=csv.reader(f'log_penjualan.csv')
#         for row in reader:
#             tahun.append(row[0][:4])
#             penjualan.append(int(row[4])* int(row[5]))


#     plt.plot(tahun, penjualan, marker='1', color='green', linestyle="-")
#     plt.title("Rekap Penjualan Barang Supermarket Kasir")
#     plt.xlabel("Tahun")
#     plt.ylabel("Penjualan")

#     plt.show()

# diagaram_garis('log_penjualan.csv')

import matplotlib.pyplot as plt
import csv

def diagram_garis(filename):
    hari = []
    penjualan = []
    
    with open(filename, mode='r') as file:
        reader = csv.DictReader(file)
        
        for row in reader:
            hari.append(row['time'][:10])
            penjualan.append(int(row['harga']) * int(row['jumlah']))
    
    plt.plot(hari, penjualan, marker='o', color='green', linestyle='-')
    plt.title("Rekap Penjualan Barang Supermarket Kasir")
    plt.xlabel("Hari")
    plt.ylabel("Penjualan")
    plt.xticks(rotation=45)
    plt.tight_layout()
    plt.show()

diagram_garis('log_penjualan.csv')
