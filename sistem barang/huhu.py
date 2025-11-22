import csv
import time
import os

def create_akun(filename):
 
    data = [
        {'id':'1','Username':'awangga','Password':'awang123'},
        {'id':'2','Username':'novandra','Password':'novandra234'},
        {'id':'3','Username':'varhane','Password':'varhane345'}
    ]
    # header = ["Time, username, password, status"]
    with open(filename,mode='w',newline='') as file:
        header = ['id','Username','Password']
        writer = csv.DictWriter(file, fieldnames=header)
        writer.writeheader()
        writer.writerows(data)
create_akun('akun.csv')
 
def catat_login(log_filename, username, password, status):
    timestamp = time.strftime("%Y-%m-%d %H:%M:%S")
    with open(log_filename, mode='a', newline='') as file:
        writer = csv.DictWriter(file,delimiter=',')
        writer.writerow([timestamp, username, password, status])

def login_admin(filename,log_login):
    username = input("Masukan Username : ")
    password = input("Masukan Password : ")
    with open(filename,mode='r') as file:
        header = ['id','Username','Password']
        reader =  csv.DictReader(file,delimiter=',')
        
        for row in reader:
            if row['Username'] == username and row ['Password'] == password:
                print('login sukses')
                catat_login(log_login, username, password, 'sukses')
                return
        else:
            print("login Gagal")
            catat_login(log_login, username, password, 'gagal')
os.system('cls')       
login_admin('akun.csv','log_login_access.csv')