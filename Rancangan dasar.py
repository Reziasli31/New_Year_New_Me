import sys
import random
import time
import signal
def AngkaAcak():
    return random.randint(1, 100)
def cetakAngka(angka):
    A = AngkaAcak()
    print(f"Angka Acak: {A}")
    
def Keluar(signum, frame):
    print("\nProgram dihentikan.")
    sys.exit(0)

signal.signal(signal.SIGINT, Keluar)
print("Tekan Ctrl+C untuk menghentikan program.")

cetakAngka(AngkaAcak())
while True:
    time.sleep(1)
    cetakAngka(AngkaAcak()) 