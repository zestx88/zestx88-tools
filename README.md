# zestx88-tools
Ferramenta de OSINT e rede para terminal - IP, rastreamento e dispositivos Wi-Fi
🚀 Como Usar - Zestx88 Tools
Requisitos

Python 3.8 ou superior
Conexão com internet (para IP público e rastreamento)


1. Windows
Instalação:

Baixe e instale o Python em: python.org
Abra o Prompt de Comando como Administrador
Instale as bibliotecas necessárias:

Bashpip install colorama requests

Coloque o arquivo zestx88.py em uma pasta fácil (ex: Desktop)

Como rodar:
Bashcd Desktop
python zestx88.py
Importante: Rode sempre como Administrador para a função de dispositivos Wi-Fi funcionar melhor.

2. Linux (Ubuntu, Kali, Debian, etc)
Instalação:
Bash# Atualizar pacotes
sudo apt update && sudo apt upgrade -y

# Instalar Python e dependências
sudo apt install python3 python3-pip -y

# Instalar bibliotecas
pip3 install colorama requests
Como rodar:
Bashcd /caminho/para/o/projeto
python3 zestx88.py
Para melhor resultado no scan de dispositivos:
Bashsudo python3 zestx88.py

3. Termux (Android)
Instalação passo a passo:

Abra o Termux e atualize:

Bashpkg update && pkg upgrade -y

Instale o Python:

Bashpkg install python -y

Instale as bibliotecas:

Bashpip install colorama requests

Instale ferramentas extras para scan de rede:

Bashpkg install arp-scan net-tools -y
Como rodar:
Bashcd $HOME/zestx88-tools
python zestx88.py
Dicas importantes no Termux:

Para o scan de dispositivos Wi-Fi funcionar melhor, use:Bashtermux-wake-lock
sudo python zestx88.py
O Termux precisa de permissão de localização às vezes (conceda nas configurações do Android).


Como clonar direto do GitHub (Todos os sistemas)
Bashgit clone https://github.com/SEU_USUARIO/zestx88-tools.git
cd zestx88-tools
Depois instale as dependências conforme o sistema acima.

Funcionalidades e Avisos





























FunçãoWindowsLinuxTermuxIP Local + Público✅✅✅Rastreamento de IP✅✅✅Dispositivos no Wi-Fi✅*✅**✅***
* Melhor com Administrador
** Melhor com sudo
*** Resultados limitados no Android
