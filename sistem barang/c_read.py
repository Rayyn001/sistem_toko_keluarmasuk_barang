import csv

def read(filename):
    with open(filename,mode='r') as file:
        reader=csv.reader(file)
        for row in reader:
            print(row)
read('barang.csv')