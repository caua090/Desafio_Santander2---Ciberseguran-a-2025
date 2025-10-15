import os

# ATENÇÃO: Este script modifica arquivos. Use apenas em uma VM de teste.

# Chave simples para "criptografia" XOR. Em um ransomware real, seria muito mais complexa.
XOR_KEY = 0xAB

def xor_cipher(data, key):
    """Aplica uma cifra XOR simples nos dados."""
    return bytes([b ^ key for b in data])

def simulate_ransomware(start_path, encrypt=True):
    """
    Procura por arquivos .txt e aplica/reverte a cifra XOR.
    """
    if not os.path.isdir(start_path):
        print(f"Erro: O caminho '{start_path}' não é um diretório válido.")
        return

    action = "Criptografando" if encrypt else "Descriptografando"
    print(f"--- Simulando Ransomware: {action} arquivos em '{start_path}' ---")

    # Percorre todos os diretórios e arquivos a partir do caminho inicial
    for root, dirs, files in os.walk(start_path):
        for file in files:
            # Filtra apenas por arquivos .txt
            if file.endswith(".txt"):
                file_path = os.path.join(root, file)
                try:
                    # Lê o conteúdo do arquivo em modo binário
                    with open(file_path, 'rb') as f:
                        content = f.read()
                    
                    # Aplica a cifra XOR
                    processed_content = xor_cipher(content, XOR_KEY)
                    
                    # Escreve o conteúdo modificado de volta no arquivo
                    with open(file_path, 'wb') as f:
                        f.write(processed_content)
                        
                    print(f"[*] Arquivo processado: {file_path}")

                except Exception as e:
                    print(f"[!] Falha ao processar o arquivo {file_path}: {e}")
    
    print("\n--- Simulação Concluída ---")

if __name__ == "__main__":
    # O script vai operar no diretório 'test_files' que será criado.
    # Isso evita que ele afete arquivos importantes acidentalmente.
    
    test_dir = "test_files_for_malware_sim"
    if not os.path.exists(test_dir):
        os.makedirs(test_dir)
        
    # Cria alguns arquivos de teste
    with open(os.path.join(test_dir, "documento1.txt"), "w") as f:
        f.write("Este é um arquivo de teste secreto.")
    with open(os.path.join(test_dir, "notas.txt"), "w") as f:
        f.write("Reunião às 15h.")
    
    print("Ambiente de teste criado com arquivos em './test_files_for_malware_sim/'")
    
    # Menu de escolha para o usuário
    print("\nO que você deseja fazer?")
    print("1. Criptografar arquivos (Simular ataque)")
    print("2. Descriptografar arquivos (Simular resgate)")
    choice = input("Escolha uma opção (1 ou 2): ")

    if choice == '1':
        simulate_ransomware(test_dir, encrypt=True)
        print("\nArquivos 'criptografados'. Tente abri-los para ver o resultado.")
    elif choice == '2':
        simulate_ransomware(test_dir, encrypt=False)
        print("\nArquivos 'descriptografados'. Verifique se o conteúdo voltou ao normal.")
    else:
        print("Opção inválida.")
