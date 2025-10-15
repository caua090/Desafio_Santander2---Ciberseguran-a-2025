import os
import winreg as reg
import sys

def add_to_startup():
    """
    Adiciona o script atual à inicialização do Windows para simular persistência.
    """
    # Este script é projetado para Windows.
    if os.name != 'nt':
        print("Este script de persistência é projetado para Windows.")
        return

    try:
        # Caminho para o executável do Python que está rodando o script
        python_exe = sys.executable
        # Caminho completo para este script
        script_path = os.path.abspath(__file__)

        # Chave de registro para a inicialização do usuário atual
        key_path = r"Software\Microsoft\Windows\CurrentVersion\Run"
        
        # Nome da entrada no registro
        entry_name = "SimuladorMalware"

        # Abre a chave do registro. Se não existir, ela não será criada.
        with reg.OpenKey(reg.HKEY_CURRENT_USER, key_path, 0, reg.KEY_SET_VALUE) as reg_key:
            # Cria o comando que será executado (ex: "C:\Python\python.exe "C:\path\to\script.py")
            command = f'"{python_exe}" "{script_path}"'
            # Adiciona o valor ao registro
            reg.SetValueEx(reg_key, entry_name, 0, reg.REG_SZ, command)
            print(f"Simulação de persistência bem-sucedida!")
            print(f"Verifique a chave: HKEY_CURRENT_USER\\{key_path}\\{entry_name}")

    except OSError as e:
        print(f"Erro ao tentar adicionar a chave de registro: {e}")
    except Exception as e:
        print(f"Ocorreu um erro inesperado: {e}")

if __name__ == "__main__":
    print("--- Executando Simulador de Persistência ---")
    add_to_startup()
    print("--- Simulação Concluída ---")
