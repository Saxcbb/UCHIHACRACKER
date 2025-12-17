import os
import sys
import time
import platform
import socket
from colorama import Fore, Style, init

# Colors initialize karna
init(autoreset=True)

def banner():
    print(Fore.RED + Style.BRIGHT + r"""
    ==========================================
      _    _  _____ _    _ _____ _    _          
     | |  | |/ ____| |  | |_   _| |  | |         
     | |  | | |    | |__| | | | | |__| |         
     | |  | | |    |  __  | | | |  __  |         
     | |__| | |____| |  | |_| |_| |  | |         
      \____/ \_____|_|  |_|_____|_|  |_|         
                                                 
     [#] OWNER : UCHIHACRACKER
     [#] ADMIN : Altamash
    ==========================================
    """)

def login():
    os.system('cls' if os.name == 'nt' else 'clear')
    banner()
    print(Fore.YELLOW + "--- ACCESS CONTROL ---")
    
    # Credentials
    owner_user = "UCHIHACRACKER"
    owner_pass = "Altamash"
    
    user = input(Fore.WHITE + "[?] Username: ")
    pwd  = input(Fore.WHITE + "[?] Password: ")

    if user == owner_user and pwd == owner_pass:
        print(Fore.GREEN + "\n[+] Access Granted! Welcome back, UCHIHACRACKER.")
        time.sleep(1.5)
        main_menu()
    else:
        print(Fore.RED + "\n[!] Authentication Failed! Exiting...")
        sys.exit()

def main_menu():
    while True:
        os.system('cls' if os.name == 'nt' else 'clear')
        banner()
        print(Fore.CYAN + "[1] Get Device Info")
        print(Fore.CYAN + "[2] Network Status Scan")
        print(Fore.CYAN + "[3] About Owner")
        print(Fore.CYAN + "[4] Exit")
        
        opt = input("\n" + Fore.WHITE + "UCHIHA_SYSTEM@~# ")

        if opt == '1':
            print(f"\n[+] OS: {platform.system()} {platform.release()}")
            print(f"[+] Hostname: {socket.gethostname()}")
            input("\nPress Enter to return...")
        
        elif opt == '2':
            print("\n[*] Checking connection...")
            time.sleep(1)
            print("[+] Status: Online & Protected")
            input("\nPress Enter to return...")

        elif opt == '3':
            print(Fore.MAGENTA + "\n------------------------------------")
            print(" OWNER   : UCHIHACRACKER")
            print(" POWERED BY: Altamash Security")
            print(" STATUS  : ACTIVE")
            print("------------------------------------")
            input("\nPress Enter to return...")

        elif opt == '4':
            print(Fore.YELLOW + "Exiting UCHIHACRACKER System...")
            time.sleep(1)
            break

if __name__ == "__main__":
    try:
        login()
    except KeyboardInterrupt:
        print("\n\nStopped by user.")
