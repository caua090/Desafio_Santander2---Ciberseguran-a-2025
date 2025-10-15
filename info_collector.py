import platform
import getpass
import socket
import os

def collect_system_info():
    """
    Coleta e exibe informações básicas do sistema.
    """
    print("--- Coletando Informações do Sistema ---")
    
    # Informações do Sistema Operacional
    os_info = f"{platform.system()} {platform.release()} ({platform.version()})"
    print(f"Sistema Operacional: {os_info}")
    
    # Arquitetura do sistema
    architecture = platform.machine()
    print(f"Arquitetura: {architecture}")
    
    # Nome do computador na rede
    hostname = socket.gethostname()
    print(f"Nome do Host: {hostname}")
    
    # Nome do usuário logado
    username = getpass.getuser()
    print(f"Usuário Atual: {username}")
    
    # Diretório home do usuário
    home_dir = os.path.expanduser("~")
    print(f"Diretório do Usuário: {home_dir}")
    
    print("\n--- Coleta de Informações Concluída ---")

if __name__ == "__main__":
    collect_system_info()
