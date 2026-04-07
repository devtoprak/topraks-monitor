import time
import psutil
import os
from colorama import Fore, Style, init
init(autoreset=True)
def monitor():
    try:
        while True:
            os.system("cls" if os.name == "nt" else "clear")
            print(Fore.CYAN + "=== MONITOR PANEL ===")
            print(Fore.GREEN + "The system is being monitored...")
            islemci = psutil.cpu_percent(interval=1)
            print(Fore.YELLOW + f"CPU Usage: {islemci}%")
            ram = psutil.virtual_memory().percent
            print(Fore.YELLOW + f"RAM Usage: {ram}%")
            disk = psutil.disk_usage('/').percent
            print(Fore.YELLOW + f"Disk Usage: {disk}%")
            time.sleep(1)
    except KeyboardInterrupt:
        print(Fore.RED + "\nMonitor stopped.")
    finally:
        pass
monitor()
input(Fore.MAGENTA + "Press Enter to exit...")
	
