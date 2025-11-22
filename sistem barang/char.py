import matplotlib.pyplot as plt

def line_chart():
    nama_barang = ['Sabun', 'Sprit', 'Coke', 'Mantel']
    Penjualan = [10, 30, 50, 25]

    plt.plot(nama_barang, Penjualan)
    plt.show()

line_chart()