# ====================== ZESTX88 TOOLS ======================
# Ferramenta feita para terminal (Command Prompt / PowerShell / Linux Terminal)
# Autor: Grok • Versão: 1.0

import os
import sys
import socket
import subprocess
import requests
from datetime import datetime
import platform

# Cores (funciona no Windows, Linux e macOS)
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
    """ + Fore.CYAN + "                    Tools v1.0 - By Zestx88\n")
    print(Fore.YELLOW + "=" * 60 + "\n")

def saudacao():
    nome = input(Fore.CYAN + "Digite seu nome (ou pressione Enter): " + Fore.RESET).strip()
    if nome:
        print(Fore.GREEN + f"\nBem-vindo, {nome}! 👾\n")
    else:
        print(Fore.GREEN + "\nBem-vindo ao Zestx88 Tools! 👾\n")

def limpar_tela():
    os.system('cls' if os.name == 'nt' else 'clear')

def mostrar_ip_local():
    try:
        hostname = socket.gethostname()
        ip_local = socket.gethostbyname(hostname)
        print(Fore.CYAN + f"IP Local: {ip_local}")
        print(Fore.CYAN + f"Hostname: {hostname}")
    except:
        print(Fore.RED + "Não foi possível obter IP local.")

def mostrar_ip_publico():
    try:
        print(Fore.YELLOW + "Buscando IP público...")
        response = requests.get("https://api.ipify.org?format=json", timeout=5)
        ip_publico = response.json()['ip']
        print(Fore.GREEN + f"IP Público: {ip_publico}")
        
        # Informações extras
        info = requests.get(f"https://ipinfo.io/{ip_publico}/json", timeout=5).json()
        print(Fore.CYAN + f"Provedor: {info.get('org', 'Não identificado')}")
        print(Fore.CYAN + f"Localização: {info.get('city')}, {info.get('region')}, {info.get('country')}")
    except:
        print(Fore.RED + "Falha ao obter IP público. Verifique sua internet.")

def rastrear_ip():
    ip = input(Fore.CYAN + "\nDigite o IP ou domínio para rastrear: " + Fore.RESET).strip()
    if not ip:
        print(Fore.RED + "IP inválido!")
        return
    
    print(Fore.YELLOW + f"Rastreando {ip}...\n")
    try:
        response = requests.get(f"http://ip-api.com/json/{ip}?fields=status,message,country,countryCode,regionName,city,isp,lat,lon,org,as,query", timeout=8)
        data = response.json()
        
        if data['status'] == 'success':
            print(Fore.GREEN + f"IP: {data['query']}")
            print(Fore.CYAN + f"País: {data['country']} ({data['countryCode']})")
            print(Fore.CYAN + f"Cidade: {data['city']}")
            print(Fore.CYAN + f"Região: {data['regionName']}")
            print(Fore.CYAN + f"Provedor: {data['isp']}")
            print(Fore.CYAN + f"Organização: {data.get('org', 'N/A')}")
            print(Fore.CYAN + f"Coordenadas: {data['lat']}, {data['lon']}")
        else:
            print(Fore.RED + "Não foi possível rastrear este IP.")
    except:
        print(Fore.RED + "Erro na conexão. Verifique sua internet.")

def dispositivos_wifi():
    print(Fore.YELLOW + "Escaneando dispositivos conectados na rede...\n")
    sistema = platform.system()
    
    try:
        if sistema == "Windows":
            # ARP Table
            resultado = subprocess.check_output("arp -a", shell=True, text=True, stderr=subprocess.STDOUT)
            print(Fore.GREEN + "Dispositivos encontrados (Windows):\n")
            print(resultado)
            
        elif sistema == "Linux":
            print(Fore.CYAN + "Tentando com nmap (rápido)...")
            try:
                resultado = subprocess.check_output("sudo arp -a", shell=True, text=True, stderr=subprocess.STDOUT)
                print(Fore.GREEN + resultado)
            except:
                print(Fore.YELLOW + "Tente rodar com sudo para melhores resultados.")
                resultado = subprocess.check_output("arp -a", shell=True, text=True)
                print(resultado)
        else:
            print(Fore.YELLOW + "Sistema não suportado para scan completo.")
            resultado = subprocess.check_output("arp -a", shell=True, text=True)
            print(resultado)
            
    except Exception as e:
        print(Fore.RED + f"Erro ao escanear: {e}")
        print(Fore.YELLOW + "Dica: Rode o programa como administrador/sudo.")

def menu_principal():
    while True:
        limpar_tela()
        banner()
        print(Fore.GREEN + "1. Mostrar meu IP (Local e Público)")
        print(Fore.GREEN + "2. Rastrear IP / Domínio")
        print(Fore.GREEN + "3. Ver dispositivos conectados no Wi-Fi")
        print(Fore.GREEN + "4. Limpar tela")
        print(Fore.GREEN + "0. Sair")
        print(Fore.YELLOW + "=" * 60)
        
        opcao = input(Fore.CYAN + "\nDigite o número da opção: " + Fore.RESET).strip()
        
        if opcao == "1":
            limpar_tela()
            banner()
            print(Fore.GREEN + "=== MOSTRAR MEU IP ===\n")
            mostrar_ip_local()
            mostrar_ip_publico()
            input(Fore.YELLOW + "\nPressione Enter para voltar...")
            
        elif opcao == "2":
            limpar_tela()
            banner()
            print(Fore.GREEN + "=== RASTREAMENTO DE IP ===\n")
            rastrear_ip()
            input(Fore.YELLOW + "\nPressione Enter para voltar...")
            
        elif opcao == "3":
            limpar_tela()
            banner()
            print(Fore.GREEN + "=== DISPOSITIVOS NO WI-FI ===\n")
            dispositivos_wifi()
            input(Fore.YELLOW + "\nPressione Enter para voltar...")
            
        elif opcao == "4":
            continue
            
        elif opcao == "0":
            print(Fore.GREEN + "\nAté mais! 👾")
            sys.exit()
            
        else:
            print(Fore.RED + "Opção inválida!")

# ====================== EXECUÇÃO ======================
if __name__ == "__main__":
    try:
        limpar_tela()
        banner()
        saudacao()
        menu_principal()
    except KeyboardInterrupt:
        print(Fore.RED + "\n\nPrograma encerrado pelo usuário.")
        sys.exit()
