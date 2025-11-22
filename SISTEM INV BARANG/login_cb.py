import csv
import datetime
import os

def catat_login(log_filename, username, password, status):
    with open(log_filename, mode='a', newline='') as file:
        fieldnames = ['Time', 'Username', 'Password', 'Status']
        writer = csv.DictWriter(file, fieldnames=fieldnames)

        if file.tell() == 0:
            writer.writeheader()
        
        timestamp = datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        writer.writerow({'Time': timestamp,'Username': username,'Password': password,'Status': status})

def login_admin(filename, log_login):
    with open(filename, mode='r') as file:
        reader = csv.reader(file)
        next(reader, None)
        
        username = input("Masukkan Username: ")
        password = input("Masukkan Password: ")
        
        for row in reader:
            if row[1] == username and row[2] == password:
                catat_login(log_login, username, password, 'Login Sukses!')
                print('Login sukses!')
                os.system('pause')

                from main_menu import main_menu
                main_menu()
                return
        
        print("Login gagal! Username atau password salah.")
        catat_login(log_login, username, password, 'Login Gagal!')

login_admin('SISTEM INV BARANG/akun.csv', 'SISTEM INV BARANG/log_login_access_cb.csv')