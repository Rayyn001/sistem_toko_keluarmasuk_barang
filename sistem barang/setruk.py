import datetime as dt
import csv

def struk(nama_barang, barang_terjual, harga):
    total_harga = barang_terjual * harga
    now = dt.datetime.now()   
    # print("-------")
    # print("Waktu hari ini =", now)

    struk = f""" 
    =============================== S T R U K =============================== 
    Waktu: {dt.datetime.now()} 
    Nama Barang: {nama_barang} 
    Barang Terjual: {barang_terjual} 
    Harga barang: {harga} 
    ------------------------------- 
    Total: {total_harga} 
    =============================== """
    print(struk)