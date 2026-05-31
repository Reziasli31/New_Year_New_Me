import sys #Cara keluar dari program dengan menggunakan sys.exit(0)
import random #Cara membuat angka acak dengan menggunakan random.randint
import time #Cara membuat program berhenti sejenak dengan menggunakan time.sleep
import signal #Cara menangani sinyal seperti Ctrl+C dengan menggunakan signal.signal dan signal.SIGINT
import math
import os #Cara membersihkan layar terminal dengan menggunakan os.system('cls') untuk Windows atau os.system('clear') untuk Unix/Linux/MacOS. Opsional, bisa dihapus jika tidak ingin menggunakan.

def clear_screen():
    if os.name == 'nt':
        os.system('cls')
    else:
        os.system('clear')

def AngkaAcak(): #Fungsi untuk menghasilkan angka acak antara 1 dan 100
    return random.randint(1, 100)

def cetakAngka(): #Fungsi untuk mencetak angka acak dan mengalikan dengan 2 jika peluang 10% terjadi 
    A = AngkaAcak()
    if random.random() < 0.1:
        A2 = A * 2
        print(f"Angka Acak di lipatkan: {A2}")
        return A2
    else:
        print(f"Angka Acak: {A}")
        return A
    
def Keluar(signum, frame): #Fungsi untuk menangani sinyal Ctrl+C dan keluar dari program d2yengan pesan "Program dihentikan."
    print("\nMeghentikan permainan lebih awal.")
    pilih = input("Apakah anda ingin keluar? (y/n): ").lower()
    if pilih == "y":
        print("Terima kasih sudah bermain!")
        time.sleep(2)
        sys.exit(0)
    else:
        print("Lanjutkan permainan.")
        time.sleep(2)

print("=" * 40)
print("Selamat datang di permainan angka acak!")
print("=" * 40)
print("Aturan permainan:")
print("1. Anda memiliki uang untuk bermain.")
print("2. Setiap putaran mengurangi uang Anda sebesar 1.")
print("3. Jika Anda mendapatkan angka tertentu, Anda akan menerima hadiah.")

uang = 0 #Variabel global untuk menyimpan jumlah uang
print(f"Uang anda saat ini: {uang}") #Menampilkan jumlah uang saat ini kepada pemain sebelum memulai permainan.

signal.signal(signal.SIGINT, Keluar) #Menangani sinyal Ctrl+C dengan memanggil fungsi Keluar saat sinyal SIGINT diterima
print("Tekan Ctrl+C untuk menghentikan permainan.")

pertama = True #Flag untuk cek apakah permainan pertama kali dijalankan
A = set() #Set global untuk menyimpan angka yang sudah didapatkan
C = len(range(1, 11)) #Angka 1 - 10 sebagai angka yang akan disimpan

def main(): #Fungsi utama untuk menjalankan permainan
    global pertama, uang, A #Gunakan variabel global agar konsisten
    
    if not pertama:
        clear_screen() #Membersihkan layar terminal sebelum memulai permainan. Opsional
    else:
        pertama = False    
    while True:
        try:
            uang = int(input("Masukkan jumlah uang: ")) #Meminta input jumlah uang dari pengguna
            break
        except ValueError:
            print("Input tidak valid. Masukkan angka.")
    
    if uang <= 0: #Memeriksa apakah jumlah uang yang dimasukkan kurang dari atau sama dengan 0
        print("Anda sama sekali tidak mengisinya")
        time.sleep(5)
        main()

    A = set() #Reset set angkay
    
    print(f"Uang anda saat ini: {uang}") #Menampilkan jumlah uang saat ini kepada pemain
    mulai() #Memanggil fungsi mulai untuk menjalankan loop permainan

def mulai(): #Loop utama permainan
    global uang, A
    while uang > 0: #Loop selama uang masih ada
        time.sleep(1) #Jeda 1 detik
        uang -= 1
        

        Hasil = cetakAngka() #Memanggil fungsi cetakAngka 
        if uang == 0:
            print("Uang habis!")
        if Hasil == 67 or Hasil == 69: #Jackpot
            print("Jackpot!")
            uang += 100
            print(f"Uang sekarang: {uang}")
            break
        
        elif Hasil == 50 or Hasil == 100: #Bantuan
            uang += 10
            print("Bantuan datang!")
            print(f"Uang sekarang: {uang}")
            continue
        
        elif Hasil == 200: #Super jackpot
            print("Super jackpot!")
            uang += 6767
            print(f"Uang sekarang: {uang}")
            break
        
        elif Hasil in range(1, 11): #Kumpulkan angka 1-10
            A.add(Hasil)
            print(f"Sudah dapat angka: {sorted(A)}")

            if len(A) >= C: #Jika set A sama dengan set C maka Mega jackpot! jalan
                print("Mega jackpot!")
                uang += 999999999
                print(f"Uang sekarang: {uang}")
                A.clear() #Menghapus isi set ketika Mega Jackpot! di peroleh
                break

        else:
            if random.random() < 0.01: #Hadiah kecil
                print("Anda mendapatkan hadiah kecil!")
                uang += 5
                print(f"Uang sekarang: {uang}")
                continue
            
    print("Apakah anda ingin bermain lagi? (y/n)")
    pilihan = input().lower()
    if pilihan == "y":
        if uang > 0:
            print("Gunakan Uang yang tersisa atau Tarik Uang dan masukan Uang baru?")
            pilih_uang = input("Uang sisa atau Uang Baru (s/b): ").lower()
            if pilih_uang == "s":
                print("Memainkan permainan ulang dengan uang tersisa...")
                time.sleep(2)
                print(f"Uang tersisa yang anda miliki: {uang}")
                time.sleep(2)
                clear_screen()
                mulai()
            else:
                print("Anda menarik uang dan memulai permainan dengan uang baru...")
                time.sleep(2)
                main()
        elif uang == 0:
            print("Isi Uang atau akhiri permainan? (i/a)")
            pilihan = input().lower()
            if pilihan == "i":
                print("memproses pengisian ulang...")
                time.sleep(3)
                main()
    else:
        print("anda mengakhiri permainan")
        time.sleep(5)
        print("Terima kasih sudah bermain!")
        sys.exit(1)

# Jalankan program
if __name__ == "__main__":
    main()