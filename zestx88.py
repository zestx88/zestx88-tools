# ====================== ZESTX88 TOOLS v1.1 ======================
import os
import sys
import socket
import subprocess
import requests
import platform

try:
    from colorama import init, Fore, Style
    init(autoreset=True)
except ImportError:
    class Fore:
        GREEN = '\033[92m'
        CYAN = '\033[96m'
        YELLOW = '\033[93m'
        RED = '\033[91m'
        RESET = '\033[0m'
    class Style:
        BRIGHT = '\033[1m'

def banner():
    print(Fore.GREEN + Style.BRIGHT + """
    ███████╗███████╗███████╗████████╗██╗  ██╗██╗  ██╗██████╗ 
    ██╔════╝╚══███╔╝██╔════╝╚══██╔══╝██║  ██║╚██╗██╔╝██╔══██╗
    █████╗    ███╔╝ █████╗     ██║   ███████║ ╚███╔╝ ██████╔╝
    ██╔══╝   ███╔╝  ██╔══╝     ██║   ██╔══██║ ██╔██╗ ██╔═══╝ 
    ███████╗███████╗███████╗   ██║   ██║  ██║██╔╝ ██╗██║     
    ╚══════╝╚══════╝╚══════╝   ╚═╝   ╚═╝  ╚═╝╚═╝  ╚═╝╚═╝     
    """ + Fore.CYAN + "                    Tools v1.1 - By Zestx88\n")
    print(Fore.YELLOW + "=" * 65 + "\n")

def saudacao():
    nome = input(Fore.CYAN + "Digite seu nome (ou Enter): " + Fore.RESET).strip()
    print(Fore.GREEN + f"\nBem-vindo, {nome or 'Hacker'}! 👾\n")

def limpar_tela():
    os.system('cls' if os.name == 'nt' else 'clear')

def mostrar_ip():
    print(Fore.GREEN + "=== MEU IP ===\n")
    try:
        hostname = socket.gethostname()
        ip_local = socket.gethostbyname(hostname)
        print(Fore.CYAN + f"IP Local     : {ip_local}")
        print(Fore.CYAN + f"Hostname     : {hostname}")
    except:
        print(Fore.RED + "Não foi possível pegar IP local.")

    try:
        print(Fore.YELLOW + "\nBuscando IP público...")
        ip_pub = requests.get("https://api.ipify.org?format=json", timeout=6).json()['ip']
        print(Fore.GREEN + f"IP Público   : {ip_pub}")
        info = requests.get(f"https://ipinfo.io/{ip_pub}/json", timeout=6).json()
        print(Fore.CYAN + f"Provedor     : {info.get('org', 'N/A')}")
        print(Fore.CYAN + f"Localização  : {info.get('city')}, {info.get('region')}, {info.get('country')}")
    except:
        print(Fore.RED + "Falha ao obter IP público.")

def rastrear_ip():
    print(Fore.GREEN + "=== RASTREAMENTO DE IP ===\n")
    alvo = input(Fore.CYAN + "Digite o IP ou domínio: " + Fore.RESET).strip()
    if not alvo:
        print(Fore.RED + "IP/Domínio inválido!")
        return
    print(Fore.YELLOW + f"\nRastreando {alvo}...\n")
    try:
        r = requests.get(f"http://ip-api.com/json/{alvo}", timeout=8).json()
        if r.get('status') == 'success':
            print(Fore.GREEN + f"IP/Domínio   : {r.get('query')}")
            print(Fore.CYAN + f"País         : {r.get('country')} ({r.get('countryCode')})")
            print(Fore.CYAN + f"Cidade       : {r.get('city')}")
            print(Fore.CYAN + f"Região       : {r.get('regionName')}")
            print(Fore.CYAN + f"Provedor     : {r.get('isp')}")
            print(Fore.CYAN + f"Coordenadas  : {r.get('lat')}, {r.get('lon')}")
        else:
            print(Fore.RED + "Não foi possível rastrear.")
    except:
        print(Fore.RED + "Erro de conexão.")

def dispositivos_conectados():
    print(Fore.GREEN + "=== DISPOSITIVOS NA REDE ===\n")
    try:
        print(Fore.YELLOW + "Executando arp -a...\n")
        resultado = subprocess.check_output("arp -a", shell=True, text=True, stderr=subprocess.STDOUT)
        print(Fore.GREEN + resultado)
    except Exception as e:
        print(Fore.RED + f"Erro: {e}")

def wifi_scanner():
    print(Fore.GREEN + "=== SCANNER DE REDES WI-FI ===\n")
    try:
        if platform.system() == "Windows":
            resultado = subprocess.check_output('netsh wlan show networks mode=bssid', shell=True, text=True, stderr=subprocess.STDOUT)
            print(Fore.GREEN + resultado)
        else:
            print(Fore.YELLOW + "Escaneando com nmcli...\n")
            resultado = subprocess.check_output("nmcli dev wifi list", shell=True, text=True, stderr=subprocess.STDOUT)
            print(Fore.GREEN + resultado)
    except Exception as e:
        print(Fore.RED + f"Erro: {e}")
        print(Fore.YELLOW + "Dica: Rode o programa com sudo (no Linux/Termux)")

def menu_principal():
    while True:
        limpar_tela()
        banner()
        print(Fore.GREEN + "1. Mostrar meu IP (Local e Público)")
        print(Fore.GREEN + "2. Rastrear IP / Domínio")
        print(Fore.GREEN + "3. Ver dispositivos conectados no Wi-Fi")
        print(Fore.GREEN + "4. Scanner de Redes Wi-Fi")
        print(Fore.GREEN + "5. Limpar tela")
        print(Fore.GREEN + "0. Sair")
        print(Fore.YELLOW + "=" * 65)
        
        opcao = input(Fore.CYAN + "\nDigite o número da opção: " + Fore.RESET).strip()

        if opcao == "1":
            limpar_tela()
            banner()
            mostrar_ip()
            input(Fore.YELLOW + "\nPressione Enter para voltar...")
        elif opcao == "2":
            limpar_tela()
            banner()
            rastrear_ip()
            input(Fore.YELLOW + "\nPressione Enter para voltar...")
        elif opcao == "3":
            limpar_tela()
            banner()
            dispositivos_conectados()
            input(Fore.YELLOW + "\nPressione Enter para voltar...")
        elif opcao == "4":
            limpar_tela()
            banner()
            wifi_scanner()
            input(Fore.YELLOW + "\nPressione Enter para voltar...")
        elif opcao == "5":
            continue
        elif opcao == "0":
            print(Fore.GREEN + "\nAté mais! 👾")
            sys.exit(0)
        else:
            print(Fore.RED + "Opção inválida!")

if __name__ == "__main__":
    try:
        limpar_tela()
        banner()
        saudacao()
        menu_principal()
    except KeyboardInterrupt:
        print(Fore.RED + "\n\nPrograma encerrado.")
        sys.exit(0)
