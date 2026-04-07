import time
import psutil
import os
from colorama import Fore, Style, init
init(autoreset=True)
def monitor():
    try:
        while True:
            os.system("cls" if os.name == "nt" else "clear")
            print(Fore.CYAN + "=== MONITOR PANELİ ===")
            print(Fore.GREEN + "Sistem izleniyor...")
            islemci = psutil.cpu_percent(interval=1)
            print(Fore.YELLOW + f"İşlemci Kullanımı: {islemci}%")
            ram = psutil.virtual_memory().percent
            print(Fore.YELLOW + f"RAM Kullanımı: {ram}%")
            disk = psutil.disk_usage('/').percent
            print(Fore.YELLOW + f"Disk Kullanımı: {disk}%")
            time.sleep(1)
    except KeyboardInterrupt:
        print(Fore.RED + "\nMonitor durduruldu.")
    finally:
        pass
monitor()
input(Fore.MAGENTA + "Çıkmak için Enter tuşuna basın...")
            
	
